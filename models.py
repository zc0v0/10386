from dataclasses import dataclass
from typing import List, Dict
import random

@dataclass
class TechnologyLevel:
    name: str
    node: int  # nm
    year: int
    development_cost: float
    yield_base: float  # 基础良率

TECHNOLOGY_LEVELS = [
    TechnologyLevel("180nm", 180, 1999, 5.0, 0.85),
    TechnologyLevel("130nm", 130, 2001, 8.0, 0.80),
    TechnologyLevel("90nm", 90, 2003, 12.0, 0.75),
    TechnologyLevel("65nm", 65, 2006, 20.0, 0.70),
    TechnologyLevel("45nm", 45, 2008, 35.0, 0.65),
    TechnologyLevel("32nm", 32, 2010, 55.0, 0.60),
    TechnologyLevel("22nm", 22, 2012, 80.0, 0.55),
    TechnologyLevel("14nm", 14, 2014, 120.0, 0.50),
    TechnologyLevel("10nm", 10, 2017, 180.0, 0.45),
    TechnologyLevel("7nm", 7, 2019, 280.0, 0.40),
    TechnologyLevel("5nm", 5, 2022, 450.0, 0.35),
    TechnologyLevel("3nm", 3, 2025, 700.0, 0.30),
    TechnologyLevel("2nm", 2, 2028, 1000.0, 0.25),
]

@dataclass
class ResearchArea:
    name: str
    description: str
    base_progress_rate: float
    theory_bonus: float
    practical_bonus: float

RESEARCH_AREAS = [
    ResearchArea("材料科学", "新型半导体材料研发", 0.3, 0.5, 0.2),
    ResearchArea("晶体管设计", "晶体管结构与性能优化", 0.4, 0.3, 0.4),
    ResearchArea("光刻技术", "先进光刻工艺与设备", 0.35, 0.2, 0.5),
    ResearchArea("EDA工具", "电子设计自动化软件", 0.45, 0.4, 0.3),
    ResearchArea("封装技术", "先进封装与3D集成", 0.3, 0.2, 0.5),
    ResearchArea("量子计算", "量子芯片基础研究", 0.2, 0.8, 0.1),
]

class GameState:
    def __init__(self):
        self.year = 2000
        self.funding = 100.0  # 百万美元
        self.reputation = 50.0
        
        # 核心指标 (0-100)
        self.theory_level = 30.0
        self.practical_level = 30.0
        self.industry_integration = 30.0
        
        # 技术水平
        self.current_tech_index = 0
        self.tech_progress = 0.0
        
        # 各研究领域进度
        self.research_progress: Dict[str, float] = {
            area.name: 0.0 for area in RESEARCH_AREAS
        }
        
        # 资源分配 (百分比，总和应为100)
        self.allocation = {
            "theory": 30,
            "practical": 40,
            "industry": 30
        }
        
        # 事件日志
        self.event_log: List[str] = ["游戏开始 - 欢迎建立你的微电子学院！"]
        
        # 游戏状态
        self.game_over = False
        self.game_won = False
        self.lose_reason = ""
        
        # 统计数据
        self.stats = {
            "total_tapes_out": 0,
            "successful_tapes_out": 0,
            "tech_breakthroughs": 0,
            "industry_partners": 0
        }
    
    def get_current_tech(self) -> TechnologyLevel:
        return TECHNOLOGY_LEVELS[min(self.current_tech_index, len(TECHNOLOGY_LEVELS) - 1)]
    
    def get_yield_rate(self) -> float:
        base = self.get_current_tech().yield_base
        practical_bonus = (self.practical_level - 30) * 0.002
        theory_bonus = (self.theory_level - 30) * 0.001
        return min(0.95, max(0.05, base + practical_bonus + theory_bonus))
    
    def can_tape_out(self) -> bool:
        cost = self.get_current_tech().development_cost * 0.5
        return self.funding >= cost and self.practical_level >= 20
    
    def can_upgrade_tech(self) -> bool:
        if self.current_tech_index >= len(TECHNOLOGY_LEVELS) - 1:
            return False
        next_tech = TECHNOLOGY_LEVELS[self.current_tech_index + 1]
        return (self.funding >= next_tech.development_cost and 
                self.theory_level >= 40 and 
                self.tech_progress >= 100)
    
    def advance_year(self):
        if self.game_over:
            return
        
        self.year += 1
        
        # 计算年度收入
        income = self.calculate_annual_income()
        self.funding += income
        
        # 消耗资金
        self.funding -= 20.0  # 基础运营成本
        
        # 应用资源分配
        theory_invest = self.allocation["theory"] * 0.01 * 20
        practical_invest = self.allocation["practical"] * 0.01 * 20
        industry_invest = self.allocation["industry"] * 0.01 * 20
        
        # 理论进步
        theory_gain = (theory_invest * 0.15 + 
                      self.research_progress["材料科学"] * 0.01 +
                      self.research_progress["量子计算"] * 0.02)
        self.theory_level = min(100.0, self.theory_level + theory_gain)
        
        # 实践进步
        practical_gain = (practical_invest * 0.2 +
                         self.research_progress["晶体管设计"] * 0.01 +
                         self.research_progress["光刻技术"] * 0.015 +
                         self.research_progress["封装技术"] * 0.01)
        self.practical_level = min(100.0, self.practical_level + practical_gain)
        
        # 产学研转化
        industry_gain = (industry_invest * 0.18 +
                        self.research_progress["EDA工具"] * 0.015 +
                        self.industry_integration * 0.01)
        self.industry_integration = min(100.0, self.industry_integration + industry_gain)
        
        # 技术进步
        tech_gain = (self.theory_level * 0.05 + 
                     self.practical_level * 0.08)
        self.tech_progress = min(100.0, self.tech_progress + tech_gain)
        
        # 随机研究进展
        self.random_research_progress()
        
        # 随机事件
        self.trigger_random_events()
        
        # 检查游戏结束条件
        self.check_game_conditions()
        
        # 添加日志
        self.add_event_log(f"年份 {self.year}: 收入 ${income:.1f}M, 理论: {self.theory_level:.1f}, 实践: {self.practical_level:.1f}, 产学研: {self.industry_integration:.1f}")
    
    def calculate_annual_income(self) -> float:
        base = 15.0
        industry_bonus = self.industry_integration * 0.2
        reputation_bonus = self.reputation * 0.1
        tech_bonus = self.current_tech_index * 2.0
        return base + industry_bonus + reputation_bonus + tech_bonus
    
    def random_research_progress(self):
        for area in RESEARCH_AREAS:
            # 基于资源分配的随机进展
            if random.random() < 0.3:
                progress = (area.base_progress_rate * 
                          (1 + self.allocation["theory"] * 0.005 if area.theory_bonus > 0.5 else 
                           1 + self.allocation["practical"] * 0.005))
                self.research_progress[area.name] = min(100.0, 
                    self.research_progress[area.name] + progress)
    
    def trigger_random_events(self):
        event_chance = random.random()
        
        if event_chance < 0.15:
            # 政府拨款
            grant = random.uniform(10, 30)
            self.funding += grant
            self.reputation += 5
            self.add_event_log(f"🎉 获得政府研究拨款 ${grant:.1f}M！声誉提升。")
        
        elif event_chance < 0.25:
            # 产业合作机会
            if self.industry_integration >= 50:
                deal_value = random.uniform(20, 50)
                self.funding += deal_value
                self.industry_integration += 5
                self.stats["industry_partners"] += 1
                self.add_event_log(f"🤝 与企业达成合作，获得 ${deal_value:.1f}M 项目资金！")
        
        elif event_chance < 0.30:
            # 技术突破
            if self.theory_level >= 60 and random.random() < 0.3:
                self.tech_progress += 15
                self.stats["tech_breakthroughs"] += 1
                self.reputation += 10
                self.add_event_log(f"⚡ 重大理论突破！技术进展加速。")
        
        elif event_chance < 0.38:
            # 设备故障/事故
            damage = random.uniform(5, 15)
            self.funding -= damage
            self.practical_level -= 2
            self.add_event_log(f"⚠️ 实验室设备故障，损失 ${damage:.1f}M，实践能力略降。")
        
        elif event_chance < 0.45:
            # 人才流失
            if random.random() < 0.3:
                self.theory_level -= 3
                self.add_event_log(f"📉 核心研究员离职，理论研究受影响。")
    
    def tape_out(self) -> bool:
        if not self.can_tape_out():
            return False
        
        cost = self.get_current_tech().development_cost * 0.5
        self.funding -= cost
        self.stats["total_tapes_out"] += 1
        
        yield_rate = self.get_yield_rate()
        success = random.random() < yield_rate
        
        if success:
            self.stats["successful_tapes_out"] += 1
            self.reputation += 15
            self.practical_level += 3
            self.funding += cost * 2  # 成功流片的回报
            self.add_event_log(f"✅ 流片成功！良率 {yield_rate*100:.1f}%，获得双倍回报，声誉提升！")
        else:
            self.practical_level += 1  # 即使失败也获得经验
            self.add_event_log(f"❌ 流片失败！良率 {yield_rate*100:.1f}%，损失投资，但获得宝贵经验。")
        
        return success
    
    def upgrade_technology(self) -> bool:
        if not self.can_upgrade_tech():
            return False
        
        next_tech = TECHNOLOGY_LEVELS[self.current_tech_index + 1]
        self.funding -= next_tech.development_cost
        self.current_tech_index += 1
        self.tech_progress = 0.0
        self.reputation += 20
        self.stats["tech_breakthroughs"] += 1
        
        self.add_event_log(f"🚀 技术升级到 {next_tech.name}！开启新纪元，研发成本 ${next_tech.development_cost:.1f}M")
        return True
    
    def adjust_allocation(self, theory: int, practical: int, industry: int):
        total = theory + practical + industry
        if total != 100:
            return False
        
        self.allocation = {
            "theory": theory,
            "practical": practical,
            "industry": industry
        }
        self.add_event_log(f"📊 资源分配调整: 理论 {theory}%, 实践 {practical}%, 产学研 {industry}%")
        return True
    
    def check_game_conditions(self):
        # 胜利条件：达到2nm工艺且三项指标均>=80
        if (self.current_tech_index >= len(TECHNOLOGY_LEVELS) - 1 and 
            self.theory_level >= 80 and 
            self.practical_level >= 80 and 
            self.industry_integration >= 80):
            self.game_over = True
            self.game_won = True
            self.add_event_log("🏆 恭喜！你成功建立了世界一流的微电子学院！")
        
        # 失败条件：资金耗尽
        if self.funding < 0:
            self.game_over = True
            self.lose_reason = "资金耗尽，学院破产！"
            self.add_event_log("💀 游戏结束：" + self.lose_reason)
        
        # 失败条件：理论停滞太久（连续5年理论水平无增长）
        # 简化：理论水平过低且持续下降
        if self.theory_level < 10 and self.year > 2010:
            self.game_over = True
            self.lose_reason = "理论研究长期停滞，学院失去竞争力！"
            self.add_event_log("💀 游戏结束：" + self.lose_reason)
        
        # 失败条件：过度注重流片导致基础工艺断代
        # 即：实践很高但理论很低，且无法升级技术
        if (self.practical_level > 70 and 
            self.theory_level < 30 and 
            self.year > 2015 and 
            not self.can_upgrade_tech()):
            self.game_over = True
            self.lose_reason = "过度注重流片导致基础工艺断代，无法跟上技术发展！"
            self.add_event_log("💀 游戏结束：" + self.lose_reason)
    
    def add_event_log(self, message: str):
        self.event_log.append(f"[{self.year}] {message}")
        if len(self.event_log) > 50:
            self.event_log = self.event_log[-50:]
