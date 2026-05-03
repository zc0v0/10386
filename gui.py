import tkinter as tk
from tkinter import ttk, messagebox
from models import GameState, TECHNOLOGY_LEVELS, RESEARCH_AREAS

class ChipSimulatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("芯片产业生态沙盒模拟")
        self.root.geometry("1400x900")
        self.root.minsize(1200, 800)
        
        # 初始化游戏状态
        self.game = GameState()
        
        # 颜色主题
        self.colors = {
            'bg': '#f5f5f5',
            'card_bg': '#ffffff',
            'text': '#333333',
            'accent': '#1976D2',
            'success': '#388E3C',
            'warning': '#F57C00',
            'danger': '#D32F2F',
            'theory': '#7B1FA2',
            'practical': '#0288D1',
            'industry': '#388E3C',
            'tech': '#FF6F00',
        }
        
        # 配置样式
        self.setup_styles()
        
        # 创建界面
        self.create_menu()
        self.create_main_layout()
        
        # 初始刷新
        self.refresh_display()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # 配置样式
        style.configure('Title.TLabel', font=('Microsoft YaHei UI', 14, 'bold'), foreground=self.colors['accent'])
        style.configure('Header.TLabel', font=('Microsoft YaHei UI', 11, 'bold'), foreground=self.colors['text'])
        style.configure('Value.TLabel', font=('Microsoft YaHei UI', 16, 'bold'), foreground=self.colors['accent'])
        style.configure('Stat.TLabel', font=('Microsoft YaHei UI', 10), foreground=self.colors['text'])
        style.configure('Log.TLabel', font=('Consolas', 9), foreground=self.colors['text'])
        
        # 进度条样式
        style.configure('Theory.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['theory'])
        style.configure('Practical.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['practical'])
        style.configure('Industry.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['industry'])
        style.configure('Tech.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['tech'])
        
        # 按钮样式
        style.configure('Action.TButton', font=('Microsoft YaHei UI', 10), padding=10)
        style.configure('Success.TButton', font=('Microsoft YaHei UI', 10, 'bold'), 
                       background=self.colors['success'], foreground='white')
        style.configure('Warning.TButton', font=('Microsoft YaHei UI', 10, 'bold'),
                       background=self.colors['warning'], foreground='white')
        style.configure('Info.TButton', font=('Microsoft YaHei UI', 10, 'bold'),
                       background=self.colors['accent'], foreground='white')
    
    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="新游戏", command=self.new_game)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.root.quit)
        
        # 帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="帮助", menu=help_menu)
        help_menu.add_command(label="游戏说明", command=self.show_help)
        help_menu.add_command(label="关于", command=self.show_about)
    
    def create_main_layout(self):
        # 主容器
        main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 顶部状态栏
        self.create_status_bar(main_frame)
        
        # 中间内容区 (左右分栏)
        content_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        content_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # 左侧面板 (状态和控制)
        left_frame = tk.Frame(content_frame, bg=self.colors['bg'])
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # 核心指标区
        self.create_core_metrics_panel(left_frame)
        
        # 技术进度区
        self.create_tech_panel(left_frame)
        
        # 研究领域区
        self.create_research_panel(left_frame)
        
        # 右侧面板 (控制和日志)
        right_frame = tk.Frame(content_frame, bg=self.colors['bg'])
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # 资源分配控制
        self.create_allocation_panel(right_frame)
        
        # 操作按钮区
        self.create_action_panel(right_frame)
        
        # 事件日志区
        self.create_log_panel(right_frame)
        
        # 底部状态栏
        self.create_bottom_status(main_frame)
    
    def create_status_bar(self, parent):
        status_frame = tk.Frame(parent, bg=self.colors['card_bg'], relief=tk.RAISED, bd=1)
        status_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 年份
        year_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        year_frame.pack(side=tk.LEFT, padx=20, pady=15)
        ttk.Label(year_frame, text="年份", style='Stat.TLabel').pack()
        self.year_label = ttk.Label(year_frame, text="2000", style='Value.TLabel')
        self.year_label.pack()
        
        # 分隔线
        ttk.Separator(status_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
        # 资金
        funding_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        funding_frame.pack(side=tk.LEFT, padx=20, pady=15)
        ttk.Label(funding_frame, text="资金 (百万美元)", style='Stat.TLabel').pack()
        self.funding_label = ttk.Label(funding_frame, text="$100.0M", style='Value.TLabel')
        self.funding_label.pack()
        
        ttk.Separator(status_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
        # 声誉
        reputation_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        reputation_frame.pack(side=tk.LEFT, padx=20, pady=15)
        ttk.Label(reputation_frame, text="声誉", style='Stat.TLabel').pack()
        self.reputation_label = ttk.Label(reputation_frame, text="50/100", style='Value.TLabel')
        self.reputation_label.pack()
        
        ttk.Separator(status_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
        # 当前工艺节点
        tech_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        tech_frame.pack(side=tk.LEFT, padx=20, pady=15)
        ttk.Label(tech_frame, text="当前工艺", style='Stat.TLabel').pack()
        self.tech_label = ttk.Label(tech_frame, text="180nm", style='Value.TLabel')
        self.tech_label.pack()
        
        ttk.Separator(status_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
        # 流片良率
        yield_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        yield_frame.pack(side=tk.LEFT, padx=20, pady=15)
        ttk.Label(yield_frame, text="预计良率", style='Stat.TLabel').pack()
        self.yield_label = ttk.Label(yield_frame, text="85%", style='Value.TLabel')
        self.yield_label.pack()
    
    def create_core_metrics_panel(self, parent):
        frame = tk.LabelFrame(parent, text="核心能力指标", bg=self.colors['card_bg'], 
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.X, pady=(0, 10))
        
        # 理论水平
        theory_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        theory_frame.pack(fill=tk.X, padx=15, pady=10)
        ttk.Label(theory_frame, text="📚 底层理论突破", foreground=self.colors['theory'],
                 font=('Microsoft YaHei UI', 10, 'bold')).pack(side=tk.LEFT)
        self.theory_value = ttk.Label(theory_frame, text="30/100", style='Stat.TLabel')
        self.theory_value.pack(side=tk.RIGHT)
        
        self.theory_progress = ttk.Progressbar(frame, length=300, mode='determinate', 
                                                style='Theory.Horizontal.TProgressbar')
        self.theory_progress.pack(fill=tk.X, padx=15, pady=(0, 10))
        self.theory_progress['value'] = 30
        
        # 实践水平
        practical_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        practical_frame.pack(fill=tk.X, padx=15, pady=10)
        ttk.Label(practical_frame, text="🔬 流片成功率", foreground=self.colors['practical'],
                 font=('Microsoft YaHei UI', 10, 'bold')).pack(side=tk.LEFT)
        self.practical_value = ttk.Label(practical_frame, text="30/100", style='Stat.TLabel')
        self.practical_value.pack(side=tk.RIGHT)
        
        self.practical_progress = ttk.Progressbar(frame, length=300, mode='determinate',
                                                   style='Practical.Horizontal.TProgressbar')
        self.practical_progress.pack(fill=tk.X, padx=15, pady=(0, 10))
        self.practical_progress['value'] = 30
        
        # 产学研转化
        industry_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        industry_frame.pack(fill=tk.X, padx=15, pady=10)
        ttk.Label(industry_frame, text="🤝 产学研转化", foreground=self.colors['industry'],
                 font=('Microsoft YaHei UI', 10, 'bold')).pack(side=tk.LEFT)
        self.industry_value = ttk.Label(industry_frame, text="30/100", style='Stat.TLabel')
        self.industry_value.pack(side=tk.RIGHT)
        
        self.industry_progress = ttk.Progressbar(frame, length=300, mode='determinate',
                                                  style='Industry.Horizontal.TProgressbar')
        self.industry_progress.pack(fill=tk.X, padx=15, pady=10)
        self.industry_progress['value'] = 30
    
    def create_tech_panel(self, parent):
        frame = tk.LabelFrame(parent, text="技术发展路线", bg=self.colors['card_bg'],
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.X, pady=(0, 10))
        
        # 技术路线图显示
        tech_roadmap_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        tech_roadmap_frame.pack(fill=tk.X, padx=15, pady=10)
        
        self.tech_roadmap_labels = []
        for i, tech in enumerate(TECHNOLOGY_LEVELS):
            label = tk.Label(tech_roadmap_frame, text=tech.name, 
                           bg='#e0e0e0', fg='#666666',
                           font=('Microsoft YaHei UI', 8),
                           padx=8, pady=4, relief=tk.RAISED)
            label.pack(side=tk.LEFT, padx=3)
            self.tech_roadmap_labels.append(label)
        
        # 下一代技术信息
        next_tech_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        next_tech_frame.pack(fill=tk.X, padx=15, pady=10)
        
        ttk.Label(next_tech_frame, text="下一代技术:", style='Stat.TLabel').pack(side=tk.LEFT)
        self.next_tech_label = ttk.Label(next_tech_frame, text="130nm (需要$8.0M)", style='Stat.TLabel')
        self.next_tech_label.pack(side=tk.LEFT, padx=10)
        
        # 技术进度条
        tech_progress_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        tech_progress_frame.pack(fill=tk.X, padx=15, pady=10)
        ttk.Label(tech_progress_frame, text="技术积累进度:", style='Stat.TLabel').pack(side=tk.LEFT)
        self.tech_progress_value = ttk.Label(tech_progress_frame, text="0%", style='Stat.TLabel')
        self.tech_progress_value.pack(side=tk.RIGHT)
        
        self.tech_progress_bar = ttk.Progressbar(frame, length=300, mode='determinate',
                                                  style='Tech.Horizontal.TProgressbar')
        self.tech_progress_bar.pack(fill=tk.X, padx=15, pady=10)
    
    def create_research_panel(self, parent):
        frame = tk.LabelFrame(parent, text="研究领域进度", bg=self.colors['card_bg'],
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # 创建两列布局
        left_col = tk.Frame(frame, bg=self.colors['card_bg'])
        left_col.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        right_col = tk.Frame(frame, bg=self.colors['card_bg'])
        right_col.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.research_progress_bars = {}
        
        for i, area in enumerate(RESEARCH_AREAS):
            col = left_col if i < 3 else right_col
            
            area_frame = tk.Frame(col, bg=self.colors['card_bg'])
            area_frame.pack(fill=tk.X, pady=5)
            
            label_frame = tk.Frame(area_frame, bg=self.colors['card_bg'])
            label_frame.pack(fill=tk.X)
            
            ttk.Label(label_frame, text=f"🔬 {area.name}", style='Stat.TLabel').pack(side=tk.LEFT)
            value_label = ttk.Label(label_frame, text="0%", style='Stat.TLabel')
            value_label.pack(side=tk.RIGHT)
            
            progress_bar = ttk.Progressbar(area_frame, length=150, mode='determinate')
            progress_bar.pack(fill=tk.X, pady=(2, 0))
            
            self.research_progress_bars[area.name] = {
                'label': value_label,
                'bar': progress_bar
            }
    
    def create_allocation_panel(self, parent):
        frame = tk.LabelFrame(parent, text="资源分配 (总和必须为100%)", bg=self.colors['card_bg'],
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.X, pady=(0, 10))
        
        # 理论研究滑块
        theory_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        theory_frame.pack(fill=tk.X, padx=15, pady=8)
        ttk.Label(theory_frame, text="📚 理论研究:", foreground=self.colors['theory']).pack(side=tk.LEFT)
        
        self.theory_slider_var = tk.IntVar(value=30)
        self.theory_slider = ttk.Scale(theory_frame, from_=0, to=100, variable=self.theory_slider_var,
                                        orient=tk.HORIZONTAL, command=self.on_slider_change)
        self.theory_slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        self.theory_slider_label = ttk.Label(theory_frame, text="30%", width=5)
        self.theory_slider_label.pack(side=tk.RIGHT)
        
        # 实践研发滑块
        practical_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        practical_frame.pack(fill=tk.X, padx=15, pady=8)
        ttk.Label(practical_frame, text="🔬 实践研发:", foreground=self.colors['practical']).pack(side=tk.LEFT)
        
        self.practical_slider_var = tk.IntVar(value=40)
        self.practical_slider = ttk.Scale(practical_frame, from_=0, to=100, variable=self.practical_slider_var,
                                          orient=tk.HORIZONTAL, command=self.on_slider_change)
        self.practical_slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        self.practical_slider_label = ttk.Label(practical_frame, text="40%", width=5)
        self.practical_slider_label.pack(side=tk.RIGHT)
        
        # 产学研转化滑块
        industry_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        industry_frame.pack(fill=tk.X, padx=15, pady=8)
        ttk.Label(industry_frame, text="🤝 产学研转化:", foreground=self.colors['industry']).pack(side=tk.LEFT)
        
        self.industry_slider_var = tk.IntVar(value=30)
        self.industry_slider = ttk.Scale(industry_frame, from_=0, to=100, variable=self.industry_slider_var,
                                         orient=tk.HORIZONTAL, command=self.on_slider_change)
        self.industry_slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        self.industry_slider_label = ttk.Label(industry_frame, text="30%", width=5)
        self.industry_slider_label.pack(side=tk.RIGHT)
        
        # 分配总计和应用按钮
        allocation_control_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        allocation_control_frame.pack(fill=tk.X, padx=15, pady=10)
        
        ttk.Label(allocation_control_frame, text="总计:", style='Stat.TLabel').pack(side=tk.LEFT)
        self.allocation_total_label = ttk.Label(allocation_control_frame, text="100%", style='Value.TLabel')
        self.allocation_total_label.pack(side=tk.LEFT, padx=5)
        
        self.apply_allocation_btn = ttk.Button(allocation_control_frame, text="应用分配", 
                                                command=self.apply_allocation, style='Action.TButton')
        self.apply_allocation_btn.pack(side=tk.RIGHT)
    
    def on_slider_change(self, *args):
        theory = self.theory_slider_var.get()
        practical = self.practical_slider_var.get()
        industry = self.industry_slider_var.get()
        
        self.theory_slider_label.config(text=f"{theory}%")
        self.practical_slider_label.config(text=f"{practical}%")
        self.industry_slider_label.config(text=f"{industry}%")
        
        total = theory + practical + industry
        self.allocation_total_label.config(text=f"{total}%")
        
        # 根据总数改变颜色
        if total == 100:
            self.allocation_total_label.config(foreground=self.colors['success'])
        else:
            self.allocation_total_label.config(foreground=self.colors['danger'])
    
    def apply_allocation(self):
        theory = self.theory_slider_var.get()
        practical = self.practical_slider_var.get()
        industry = self.industry_slider_var.get()
        
        if theory + practical + industry != 100:
            messagebox.showwarning("分配错误", "资源分配总和必须为100%！")
            return
        
        self.game.adjust_allocation(theory, practical, industry)
        self.refresh_display()
        messagebox.showinfo("成功", "资源分配已更新！")
    
    def create_action_panel(self, parent):
        frame = tk.LabelFrame(parent, text="操作面板", bg=self.colors['card_bg'],
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.X, pady=(0, 10))
        
        button_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        button_frame.pack(fill=tk.X, padx=15, pady=15)
        
        # 下一年按钮
        self.next_year_btn = ttk.Button(button_frame, text="⏩ 下一年", 
                                        command=self.next_year, style='Info.TButton', width=15)
        self.next_year_btn.pack(side=tk.LEFT, padx=5)
        
        # 流片按钮
        self.tape_out_btn = ttk.Button(button_frame, text="💎 流片", 
                                        command=self.do_tape_out, style='Warning.TButton', width=15)
        self.tape_out_btn.pack(side=tk.LEFT, padx=5)
        
        # 升级技术按钮
        self.upgrade_tech_btn = ttk.Button(button_frame, text="🚀 升级技术", 
                                            command=self.do_upgrade_tech, style='Success.TButton', width=15)
        self.upgrade_tech_btn.pack(side=tk.LEFT, padx=5)
        
        # 提示标签
        hint_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        hint_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        self.hint_label = ttk.Label(hint_frame, text="提示：平衡理论、实践和产学研转化，避免走向极端！", 
                                    style='Stat.TLabel', wraplength=400)
        self.hint_label.pack(side=tk.LEFT)
    
    def create_log_panel(self, parent):
        frame = tk.LabelFrame(parent, text="事件日志", bg=self.colors['card_bg'],
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # 创建文本框和滚动条
        log_container = tk.Frame(frame, bg=self.colors['card_bg'])
        log_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.log_text = tk.Text(log_container, font=('Consolas', 9), wrap=tk.WORD, 
                                bg='#fafafa', fg=self.colors['text'], state=tk.DISABLED)
        scrollbar = ttk.Scrollbar(log_container, orient=tk.VERTICAL, command=self.log_text.yview)
        
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_bottom_status(self, parent):
        frame = tk.Frame(parent, bg=self.colors['card_bg'], relief=tk.SUNKEN, bd=1)
        frame.pack(fill=tk.X)
        
        # 统计信息
        stats_text = (
            f"流片次数: {self.game.stats['total_tapes_out']} | "
            f"成功流片: {self.game.stats['successful_tapes_out']} | "
            f"技术突破: {self.game.stats['tech_breakthroughs']} | "
            f"产业合作: {self.game.stats['industry_partners']}"
        )
        self.stats_label = ttk.Label(frame, text=stats_text, style='Stat.TLabel')
        self.stats_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # 游戏状态
        self.game_status_label = ttk.Label(frame, text="游戏进行中...", style='Stat.TLabel')
        self.game_status_label.pack(side=tk.RIGHT, padx=10, pady=5)
    
    def next_year(self):
        if self.game.game_over:
            self.show_game_over()
            return
        
        self.game.advance_year()
        self.refresh_display()
        
        if self.game.game_over:
            self.show_game_over()
    
    def do_tape_out(self):
        if self.game.game_over:
            return
        
        if not self.game.can_tape_out():
            cost = self.game.get_current_tech().development_cost * 0.5
            messagebox.showwarning("无法流片", 
                f"流片需要 ${cost:.1f}M 资金和至少 20 点实践能力。\n"
                f"当前资金: ${self.game.funding:.1f}M, 实践能力: {self.game.practical_level:.1f}")
            return
        
        self.game.tape_out()
        self.refresh_display()
    
    def do_upgrade_tech(self):
        if self.game.game_over:
            return
        
        if not self.game.can_upgrade_tech():
            if self.game.current_tech_index >= len(TECHNOLOGY_LEVELS) - 1:
                messagebox.showinfo("技术已达顶峰", "你已经掌握了最先进的2nm工艺！")
                return
            
            next_tech = TECHNOLOGY_LEVELS[self.game.current_tech_index + 1]
            msg = (f"升级到 {next_tech.name} 需要:\n"
                  f"- 资金: ${next_tech.development_cost:.1f}M\n"
                  f"- 理论水平: >= 40\n"
                  f"- 技术积累: 100%\n\n"
                  f"当前状态:\n"
                  f"- 资金: ${self.game.funding:.1f}M\n"
                  f"- 理论水平: {self.game.theory_level:.1f}\n"
                  f"- 技术积累: {self.game.tech_progress:.1f}%")
            messagebox.showwarning("无法升级", msg)
            return
        
        self.game.upgrade_technology()
        self.refresh_display()
    
    def refresh_display(self):
        # 顶部状态栏
        self.year_label.config(text=str(self.game.year))
        self.funding_label.config(text=f"${self.game.funding:.1f}M")
        self.reputation_label.config(text=f"{self.game.reputation:.0f}/100")
        
        current_tech = self.game.get_current_tech()
        self.tech_label.config(text=current_tech.name)
        self.yield_label.config(text=f"{self.game.get_yield_rate()*100:.1f}%")
        
        # 核心指标
        self.theory_value.config(text=f"{self.game.theory_level:.1f}/100")
        self.theory_progress['value'] = self.game.theory_level
        
        self.practical_value.config(text=f"{self.game.practical_level:.1f}/100")
        self.practical_progress['value'] = self.game.practical_level
        
        self.industry_value.config(text=f"{self.game.industry_integration:.1f}/100")
        self.industry_progress['value'] = self.game.industry_integration
        
        # 技术路线图
        for i, label in enumerate(self.tech_roadmap_labels):
            if i < self.game.current_tech_index:
                label.config(bg=self.colors['success'], fg='white')
            elif i == self.game.current_tech_index:
                label.config(bg=self.colors['accent'], fg='white', relief=tk.SUNKEN)
            else:
                label.config(bg='#e0e0e0', fg='#666666', relief=tk.RAISED)
        
        # 下一代技术信息
        if self.game.current_tech_index < len(TECHNOLOGY_LEVELS) - 1:
            next_tech = TECHNOLOGY_LEVELS[self.game.current_tech_index + 1]
            self.next_tech_label.config(text=f"{next_tech.name} (需要${next_tech.development_cost:.1f}M)")
        else:
            self.next_tech_label.config(text="已达最高工艺水平！")
        
        # 技术进度
        self.tech_progress_value.config(text=f"{self.game.tech_progress:.1f}%")
        self.tech_progress_bar['value'] = self.game.tech_progress
        
        # 研究领域
        for area_name, widgets in self.research_progress_bars.items():
            progress = self.game.research_progress[area_name]
            widgets['label'].config(text=f"{progress:.1f}%")
            widgets['bar']['value'] = progress
        
        # 底部统计
        stats_text = (
            f"流片次数: {self.game.stats['total_tapes_out']} | "
            f"成功流片: {self.game.stats['successful_tapes_out']} | "
            f"技术突破: {self.game.stats['tech_breakthroughs']} | "
            f"产业合作: {self.game.stats['industry_partners']}"
        )
        self.stats_label.config(text=stats_text)
        
        # 更新日志
        self.update_log()
        
        # 更新按钮状态
        self.update_button_states()
    
    def update_log(self):
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        
        for log_entry in reversed(self.game.event_log):
            # 简单的颜色标记
            if "✅" in log_entry or "🚀" in log_entry or "🎉" in log_entry or "🤝" in log_entry or "⚡" in log_entry:
                self.log_text.insert(tk.END, log_entry + "\n", 'success')
            elif "❌" in log_entry or "💀" in log_entry or "⚠️" in log_entry or "📉" in log_entry:
                self.log_text.insert(tk.END, log_entry + "\n", 'danger')
            else:
                self.log_text.insert(tk.END, log_entry + "\n", 'normal')
        
        # 配置标签颜色
        self.log_text.tag_configure('success', foreground=self.colors['success'])
        self.log_text.tag_configure('danger', foreground=self.colors['danger'])
        self.log_text.tag_configure('normal', foreground=self.colors['text'])
        
        self.log_text.config(state=tk.DISABLED)
        self.log_text.see(tk.END)
    
    def update_button_states(self):
        # 更新按钮状态提示
        if self.game.can_tape_out():
            cost = self.game.get_current_tech().development_cost * 0.5
            self.tape_out_btn.config(text=f"💎 流片 (${cost:.1f}M)")
        else:
            self.tape_out_btn.config(text="💎 流片 (条件不足)")
        
        if self.game.can_upgrade_tech():
            next_tech = TECHNOLOGY_LEVELS[self.game.current_tech_index + 1]
            self.upgrade_tech_btn.config(text=f"🚀 升级到 {next_tech.name}")
        else:
            if self.game.current_tech_index >= len(TECHNOLOGY_LEVELS) - 1:
                self.upgrade_tech_btn.config(text="🚀 已达最高工艺")
            else:
                self.upgrade_tech_btn.config(text="🚀 升级技术 (条件不足)")
    
    def show_game_over(self):
        if self.game.game_won:
            msg = (
                "🏆 恭喜获胜！\n\n"
                "你成功建立了世界一流的微电子学院！\n\n"
                f"最终统计:\n"
                f"- 年份: {self.game.year}\n"
                f"- 最终工艺: {self.game.get_current_tech().name}\n"
                f"- 理论水平: {self.game.theory_level:.1f}\n"
                f"- 实践能力: {self.game.practical_level:.1f}\n"
                f"- 产学研转化: {self.game.industry_integration:.1f}\n"
                f"- 总流片次数: {self.game.stats['total_tapes_out']}\n"
                f"- 成功流片: {self.game.stats['successful_tapes_out']}\n"
                f"- 技术突破: {self.game.stats['tech_breakthroughs']}\n"
                f"- 产业合作: {self.game.stats['industry_partners']}"
            )
            messagebox.showinfo("游戏胜利！", msg)
        else:
            msg = (
                f"💀 游戏结束\n\n"
                f"{self.game.lose_reason}\n\n"
                f"最终统计:\n"
                f"- 年份: {self.game.year}\n"
                f"- 最终工艺: {self.game.get_current_tech().name}\n"
                f"- 资金: ${self.game.funding:.1f}M\n"
                f"- 理论水平: {self.game.theory_level:.1f}\n"
                f"- 实践能力: {self.game.practical_level:.1f}\n"
                f"- 产学研转化: {self.game.industry_integration:.1f}"
            )
            messagebox.showinfo("游戏结束", msg)
        
        # 禁用操作按钮
        self.next_year_btn.config(state=tk.DISABLED)
        self.tape_out_btn.config(state=tk.DISABLED)
        self.upgrade_tech_btn.config(state=tk.DISABLED)
        self.apply_allocation_btn.config(state=tk.DISABLED)
        
        self.game_status_label.config(text="游戏已结束 - 点击'文件'->'新游戏'重新开始")
    
    def new_game(self):
        result = messagebox.askyesno("新游戏", "确定要开始新游戏吗？当前进度将丢失。")
        if result:
            self.game = GameState()
            self.refresh_display()
            
            # 重新启用按钮
            self.next_year_btn.config(state=tk.NORMAL)
            self.tape_out_btn.config(state=tk.NORMAL)
            self.upgrade_tech_btn.config(state=tk.NORMAL)
            self.apply_allocation_btn.config(state=tk.NORMAL)
            
            # 重置滑块
            self.theory_slider_var.set(30)
            self.practical_slider_var.set(40)
            self.industry_slider_var.set(30)
            self.on_slider_change()
            
            self.game_status_label.config(text="游戏进行中...")
    
    def show_help(self):
        help_text = """
📖 芯片产业生态沙盒模拟 - 游戏说明

🎯 游戏目标：
从零开始建设一所微电子学院，在"流片成功率"、"产学研转化"
与"底层理论突破"之间寻找极限平衡，最终达到2nm工艺，
并使三项核心指标均达到80以上。

📊 核心指标：
1. 底层理论突破 (紫色)
   - 决定你能否跟上技术发展
   - 过低会导致"理论停滞"，失去竞争力
   
2. 流片成功率 (蓝色)
   - 影响流片良率和成功率
   - 成功流片可获得双倍回报
   
3. 产学研转化 (绿色)
   - 增加年度收入
   - 高时可能获得企业合作机会

⚖️ 平衡策略：
- 过度偏向理论：资金可能紧张，缺乏实践经验
- 过度偏向流片：可能导致基础工艺断代，无法升级技术
- 过度偏向产业：理论研究不足，技术发展停滞

💰 资金管理：
- 每年有基础收入 + 产学研转化收入
- 每年需支付基础运营成本
- 流片需要消耗资金（成功后双倍返还）
- 升级技术需要大量资金

⚠️ 失败条件：
1. 资金耗尽（破产）
2. 理论水平过低且年份>2010（理论停滞）
3. 实践很高但理论很低，无法升级技术（工艺断代）

💡 游戏技巧：
- 早期注重基础，适度投资理论
- 中期开始流片，但不要忽视理论积累
- 保持产学研转化以确保稳定收入
- 在技术积累达到100%且理论足够时及时升级

祝你好运！🚀
"""
        messagebox.showinfo("游戏说明", help_text)
    
    def show_about(self):
        about_text = """
芯片产业生态沙盒模拟 v1.0

一款关于微电子学院建设与芯片产业发展的策略模拟游戏。

在游戏中，你需要平衡：
- 🔬 流片成功率（实践能力）
- 📚 底层理论突破（研发能力）
- 🤝 产学研转化（产业合作）

避免：
- 资金耗尽
- 理论停滞
- 工艺断代

目标：达到2nm工艺，三项指标均80+！

使用 Python + tkinter 开发
"""
        messagebox.showinfo("关于", about_text)


def main():
    root = tk.Tk()
    app = ChipSimulatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
