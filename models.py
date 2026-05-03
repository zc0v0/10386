from dataclasses import dataclass
from typing import List, Dict, Optional
import random

@dataclass
class ChipType:
    id: str
    name: str
    icon: str
    description: str
    application_areas: List[str]
    theory_bias: float
    practical_bias: float
    industry_bias: float
    starting_bonus: Dict[str, float]
    special_ability: str
    difficulty: str
    
CHIP_TYPES = [
    ChipType(
        id="cpu",
        name="通用处理器 (CPU)",
        icon="🖥️",
        description="计算核心之王，需要全面均衡发展",
        application_areas=["个人电脑", "服务器", "数据中心", "高性能计算"],
        theory_bias=1.0,
        practical_bias=1.0,
        industry_bias=1.0,
        starting_bonus={"theory": 5, "practical": 5, "industry": 5},
        special_ability="均衡发展：三项指标增长更稳定",
        difficulty="中等"
    ),
    ChipType(
        id="gpu",
        name="图形处理器 (GPU)",
        icon="🎮",
        description="AI时代的算力引擎，注重并行计算能力",
        application_areas=["游戏", "人工智能", "深度学习", "科学计算"],
        theory_bias=1.2,
        practical_bias=0.9,
        industry_bias=1.0,
        starting_bonus={"theory": 10, "practical": 0, "industry": 5},
        special_ability="AI热潮：2010年后收入额外增长20%",
        difficulty="中等"
    ),
    ChipType(
        id="fpga",
        name="可编程逻辑 (FPGA)",
        icon="⚙️",
        description="灵活的硬件可编程方案，定制化能力强",
        application_areas=["通信设备", "工业控制", "航天航空", "原型验证"],
        theory_bias=0.9,
        practical_bias=1.2,
        industry_bias=0.9,
        starting_bonus={"theory": 0, "practical": 10, "industry": 5},
        special_ability="快速迭代：技术升级成本降低15%",
        difficulty="较难"
    ),
    ChipType(
        id="mcu",
        name="微控制器 (MCU)",
        icon="🔌",
        description="嵌入式系统的心脏，低成本低功耗",
        application_areas=["智能家居", "汽车电子", "消费电子", "工业控制"],
        theory_bias=0.8,
        practical_bias=0.9,
        industry_bias=1.3,
        starting_bonus={"theory": 0, "practical": 5, "industry": 10},
        special_ability="市场广阔：产学研转化收入额外+30%",
        difficulty="简单"
    ),
    ChipType(
        id="ai_accelerator",
        name="AI加速芯片",
        icon="🧠",
        description="专为AI模型训练和推理优化的专用芯片",
        application_areas=["大模型训练", "自动驾驶", "机器人", "语音识别"],
        theory_bias=1.3,
        practical_bias=1.0,
        industry_bias=0.8,
        starting_bonus={"theory": 15, "practical": 0, "industry": 0},
        special_ability="突破型：理论水平>80时技术进展翻倍",
        difficulty="困难"
    ),
    ChipType(
        id="memory",
        name="存储芯片",
        icon="💾",
        description="数据的载体，需要极高的可靠性和密度",
        application_areas=["智能手机", "数据中心", "个人电脑", "消费电子"],
        theory_bias=1.0,
        practical_bias=1.3,
        industry_bias=0.8,
        starting_bonus={"theory": 0, "practical": 15, "industry": 0},
        special_ability="产能为王：流片成功率额外+5%",
        difficulty="中等"
    ),
    ChipType(
        id="communication",
        name="通信芯片",
        icon="📡",
        description="连接世界的桥梁，从5G到卫星通信",
        application_areas=["5G基站", "智能手机", "物联网", "卫星通信"],
        theory_bias=1.1,
        practical_bias=1.0,
        industry_bias=1.0,
        starting_bonus={"theory": 5, "practical": 5, "industry": 5},
        special_ability="国家战略：政府拨款概率+50%",
        difficulty="中等"
    ),
    ChipType(
        id="rf",
        name="射频芯片",
        icon="📻",
        description="无线通信的前端核心，模拟技术挑战巨大",
        application_areas=["智能手机", "WiFi路由器", "蓝牙设备", "雷达"],
        theory_bias=0.8,
        practical_bias=1.4,
        industry_bias=0.9,
        starting_bonus={"theory": -5, "practical": 20, "industry": 0},
        special_ability="技术壁垒：竞争对手少，声誉增长+20%",
        difficulty="困难"
    ),
]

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
        
        # 芯片类型选择
        self.chip_type: Optional[ChipType] = None
        self.chip_type_selected = False
        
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
    
    def select_chip_type(self, chip_type: ChipType):
        if self.chip_type_selected:
            return False
        
        self.chip_type = chip_type
        self.chip_type_selected = True
        
        # 应用起始加成
        bonus = chip_type.starting_bonus
        self.theory_level = max(0.0, self.theory_level + bonus.get("theory", 0))
        self.practical_level = max(0.0, self.practical_level + bonus.get("practical", 0))
        self.industry_integration = max(0.0, self.industry_integration + bonus.get("industry", 0))
        
        self.add_event_log(f"🎯 确定主攻方向：{chip_type.icon} {chip_type.name}")
        self.add_event_log(f"   服务领域：{', '.join(chip_type.application_areas)}")
        self.add_event_log(f"   特殊能力：{chip_type.special_ability}")
        return True
    
    def get_current_tech(self) -> TechnologyLevel:
        return TECHNOLOGY_LEVELS[min(self.current_tech_index, len(TECHNOLOGY_LEVELS) - 1)]
    
    def get_yield_rate(self) -> float:
        base = self.get_current_tech().yield_base
        practical_bonus = (self.practical_level - 30) * 0.002
        theory_bonus = (self.theory_level - 30) * 0.001
        
        # 存储芯片特殊能力：流片成功率额外+5%
        chip_bonus = 0.05 if (self.chip_type and self.chip_type.id == "memory") else 0.0
        
        return min(0.95, max(0.05, base + practical_bonus + theory_bonus + chip_bonus))
    
    def can_tape_out(self) -> bool:
        cost = self.get_current_tech().development_cost * 0.5
        return self.funding >= cost and self.practical_level >= 20
    
    def get_upgrade_cost(self) -> float:
        if self.current_tech_index >= len(TECHNOLOGY_LEVELS) - 1:
            return 0.0
        next_tech = TECHNOLOGY_LEVELS[self.current_tech_index + 1]
        cost = next_tech.development_cost
        
        # FPGA特殊能力：技术升级成本降低15%
        if self.chip_type and self.chip_type.id == "fpga":
            cost *= 0.85
        
        return cost
    
    def can_upgrade_tech(self) -> bool:
        if self.current_tech_index >= len(TECHNOLOGY_LEVELS) - 1:
            return False
        cost = self.get_upgrade_cost()
        return (self.funding >= cost and 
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
        
        # 应用芯片类型偏置
        theory_bias = self.chip_type.theory_bias if self.chip_type else 1.0
        practical_bias = self.chip_type.practical_bias if self.chip_type else 1.0
        industry_bias = self.chip_type.industry_bias if self.chip_type else 1.0
        
        # CPU特殊能力：均衡发展，增长更稳定
        if self.chip_type and self.chip_type.id == "cpu":
            # 随机波动减少，取平均值
            theory_invest = (theory_invest + practical_invest + industry_invest) / 3
            practical_invest = theory_invest
            industry_invest = theory_invest
        
        # 理论进步
        theory_gain = (theory_invest * 0.15 * theory_bias + 
                      self.research_progress["材料科学"] * 0.01 +
                      self.research_progress["量子计算"] * 0.02)
        self.theory_level = min(100.0, self.theory_level + theory_gain)
        
        # 实践进步
        practical_gain = (practical_invest * 0.2 * practical_bias +
                         self.research_progress["晶体管设计"] * 0.01 +
                         self.research_progress["光刻技术"] * 0.015 +
                         self.research_progress["封装技术"] * 0.01)
        self.practical_level = min(100.0, self.practical_level + practical_gain)
        
        # 产学研转化
        industry_gain = (industry_invest * 0.18 * industry_bias +
                        self.research_progress["EDA工具"] * 0.015 +
                        self.industry_integration * 0.01)
        
        # MCU特殊能力：市场广阔，产学研转化收入额外+30%
        if self.chip_type and self.chip_type.id == "mcu":
            industry_gain *= 1.3
        
        self.industry_integration = min(100.0, self.industry_integration + industry_gain)
        
        # 技术进步
        tech_gain = (self.theory_level * 0.05 + 
                     self.practical_level * 0.08)
        
        # AI加速芯片特殊能力：理论水平>80时技术进展翻倍
        if self.chip_type and self.chip_type.id == "ai_accelerator" and self.theory_level >= 80:
            tech_gain *= 2.0
        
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
        
        income = base + industry_bonus + reputation_bonus + tech_bonus
        
        # GPU特殊能力：AI热潮，2010年后收入额外增长20%
        if self.chip_type and self.chip_type.id == "gpu" and self.year >= 2010:
            income *= 1.2
        
        # MCU特殊能力：市场广阔，产学研转化收入额外+30%
        if self.chip_type and self.chip_type.id == "mcu":
            income *= 1.15
        
        return income
    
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
        
        # 通信芯片特殊能力：政府拨款概率+50%
        gov_grant_threshold = 0.225 if (self.chip_type and self.chip_type.id == "communication") else 0.15
        
        # 射频芯片特殊能力：声誉增长+20%
        reputation_multiplier = 1.2 if (self.chip_type and self.chip_type.id == "rf") else 1.0
        
        if event_chance < gov_grant_threshold:
            # 政府拨款
            grant = random.uniform(10, 30)
            self.funding += grant
            rep_gain = int(5 * reputation_multiplier)
            self.reputation += rep_gain
            self.add_event_log(f"🎉 获得政府研究拨款 ${grant:.1f}M！声誉提升+{rep_gain}。")
        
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
                rep_gain = int(10 * reputation_multiplier)
                self.reputation += rep_gain
                self.add_event_log(f"⚡ 重大理论突破！技术进展加速，声誉+{rep_gain}。")
        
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
        
        # 射频芯片特殊能力：声誉增长+20%
        rep_multiplier = 1.2 if (self.chip_type and self.chip_type.id == "rf") else 1.0
        
        if success:
            self.stats["successful_tapes_out"] += 1
            rep_gain = int(15 * rep_multiplier)
            self.reputation += rep_gain
            self.practical_level += 3
            self.funding += cost * 2  # 成功流片的回报
            self.add_event_log(f"✅ 流片成功！良率 {yield_rate*100:.1f}%，获得双倍回报，声誉+{rep_gain}！")
        else:
            self.practical_level += 1  # 即使失败也获得经验
            self.add_event_log(f"❌ 流片失败！良率 {yield_rate*100:.1f}%，损失投资，但获得宝贵经验。")
        
        return success
    
    def upgrade_technology(self) -> bool:
        if not self.can_upgrade_tech():
            return False
        
        next_tech = TECHNOLOGY_LEVELS[self.current_tech_index + 1]
        cost = self.get_upgrade_cost()
        self.funding -= cost
        self.current_tech_index += 1
        self.tech_progress = 0.0
        
        # 射频芯片特殊能力：声誉增长+20%
        rep_gain = int(20 * 1.2) if (self.chip_type and self.chip_type.id == "rf") else 20
        self.reputation += rep_gain
        self.stats["tech_breakthroughs"] += 1
        
        if cost < next_tech.development_cost:
            self.add_event_log(f"🚀 技术升级到 {next_tech.name}！(FPGA折扣: 原价${next_tech.development_cost:.1f}M → 实际${cost:.1f}M)")
        else:
            self.add_event_log(f"🚀 技术升级到 {next_tech.name}！开启新纪元，研发成本 ${cost:.1f}M")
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
