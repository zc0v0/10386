import tkinter as tk
from tkinter import ttk, messagebox
from models import GameState, TECHNOLOGY_LEVELS, RESEARCH_AREAS, CHIP_TYPES, ChipType

class ChipTypeSelectionDialog:
    def __init__(self, parent, callback):
        self.parent = parent
        self.callback = callback
        self.selected_chip = None
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("选择主攻芯片方向")
        self.dialog.geometry("900x650")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # 居中显示
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() - self.dialog.winfo_reqwidth()) // 2
        y = (self.dialog.winfo_screenheight() - self.dialog.winfo_reqheight()) // 2
        self.dialog.geometry(f"+{x}+{y}")
        
        self.colors = {
            'bg': '#f5f5f5',
            'card_bg': '#ffffff',
            'text': '#333333',
            'accent': '#1976D2',
            'theory': '#7B1FA2',
            'practical': '#0288D1',
            'industry': '#388E3C',
            'selected': '#E3F2FD',
        }
        
        self.create_widgets()
    
    def create_widgets(self):
        # 标题
        header_frame = tk.Frame(self.dialog, bg=self.colors['bg'])
        header_frame.pack(fill=tk.X, padx=20, pady=15)
        
        title_label = tk.Label(header_frame, text="🎯 选择你的主攻芯片方向", 
                               font=('Microsoft YaHei UI', 16, 'bold'), 
                               bg=self.colors['bg'], fg=self.colors['accent'])
        title_label.pack()
        
        subtitle_label = tk.Label(header_frame, 
                                  text="每种芯片有不同的起始优势、发展偏向和特殊能力",
                                  font=('Microsoft YaHei UI', 10),
                                  bg=self.colors['bg'], fg=self.colors['text'])
        subtitle_label.pack(pady=(5, 0))
        
        # 芯片类型选择区 - 使用Canvas + Frame实现滚动
        canvas_frame = tk.Frame(self.dialog, bg=self.colors['bg'])
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        canvas = tk.Canvas(canvas_frame, bg=self.colors['bg'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=canvas.yview)
        
        self.scrollable_frame = tk.Frame(canvas, bg=self.colors['bg'])
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw", width=860)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 创建芯片卡片
        self.chip_frames = {}
        for i, chip in enumerate(CHIP_TYPES):
            row = i // 2
            col = i % 2
            self.create_chip_card(chip, row, col)
        
        # 底部按钮区
        bottom_frame = tk.Frame(self.dialog, bg=self.colors['bg'])
        bottom_frame.pack(fill=tk.X, padx=20, pady=15)
        
        self.confirm_btn = tk.Button(bottom_frame, text="确认选择", 
                                      font=('Microsoft YaHei UI', 12, 'bold'),
                                      bg=self.colors['accent'], fg='white',
                                      padx=30, pady=10,
                                      command=self.confirm_selection,
                                      state=tk.DISABLED)
        self.confirm_btn.pack(side=tk.RIGHT)
        
        hint_label = tk.Label(bottom_frame, 
                              text="提示：点击卡片选择芯片类型，不同芯片有不同的游戏体验",
                              font=('Microsoft YaHei UI', 9),
                              bg=self.colors['bg'], fg='#666666')
        hint_label.pack(side=tk.LEFT)
        
        # 鼠标滚轮支持
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
    
    def create_chip_card(self, chip: ChipType, row: int, col: int):
        # 确定颜色
        if chip.theory_bias > 1.0:
            bias_color = self.colors['theory']
            bias_text = "偏理论"
        elif chip.practical_bias > 1.0:
            bias_color = self.colors['practical']
            bias_text = "偏实践"
        elif chip.industry_bias > 1.0:
            bias_color = self.colors['industry']
            bias_text = "偏产业"
        else:
            bias_color = self.colors['accent']
            bias_text = "均衡型"
        
        # 难度颜色
        difficulty_colors = {
            "简单": "#4CAF50",
            "中等": "#FF9800",
            "较难": "#FF5722",
            "困难": "#E91E63",
        }
        diff_color = difficulty_colors.get(chip.difficulty, self.colors['text'])
        
        card_frame = tk.Frame(self.scrollable_frame, bg=self.colors['card_bg'], 
                              relief=tk.RAISED, bd=2, padx=10, pady=10)
        card_frame.grid(row=row, column=col, padx=10, pady=8, sticky="nsew")
        
        # 配置grid权重
        self.scrollable_frame.grid_columnconfigure(col, weight=1)
        
        # 标题区
        header = tk.Frame(card_frame, bg=self.colors['card_bg'])
        header.pack(fill=tk.X)
        
        icon_label = tk.Label(header, text=chip.icon, font=('Segoe UI Emoji', 24),
                              bg=self.colors['card_bg'])
        icon_label.pack(side=tk.LEFT)
        
        name_frame = tk.Frame(header, bg=self.colors['card_bg'])
        name_frame.pack(side=tk.LEFT, padx=10)
        
        name_label = tk.Label(name_frame, text=chip.name, 
                              font=('Microsoft YaHei UI', 12, 'bold'),
                              bg=self.colors['card_bg'], fg=self.colors['text'])
        name_label.pack(anchor='w')
        
        tags_frame = tk.Frame(name_frame, bg=self.colors['card_bg'])
        tags_frame.pack(anchor='w', pady=(2, 0))
        
        bias_tag = tk.Label(tags_frame, text=bias_text, 
                           font=('Microsoft YaHei UI', 8),
                           bg=bias_color, fg='white', padx=6, pady=1)
        bias_tag.pack(side=tk.LEFT, padx=(0, 5))
        
        diff_tag = tk.Label(tags_frame, text=f"难度: {chip.difficulty}",
                           font=('Microsoft YaHei UI', 8),
                           bg=diff_color, fg='white', padx=6, pady=1)
        diff_tag.pack(side=tk.LEFT)
        
        # 描述
        desc_label = tk.Label(card_frame, text=chip.description,
                             font=('Microsoft YaHei UI', 9),
                             bg=self.colors['card_bg'], fg=self.colors['text'],
                             wraplength=380, justify=tk.LEFT)
        desc_label.pack(fill=tk.X, pady=(8, 5))
        
        # 应用领域
        app_label = tk.Label(card_frame, text=f"📌 应用领域: {', '.join(chip.application_areas)}",
                            font=('Microsoft YaHei UI', 8),
                            bg=self.colors['card_bg'], fg='#666666')
        app_label.pack(anchor='w')
        
        # 起始加成
        bonus_text = []
        if chip.starting_bonus.get("theory", 0) > 0:
            bonus_text.append(f"理论+{chip.starting_bonus['theory']}")
        elif chip.starting_bonus.get("theory", 0) < 0:
            bonus_text.append(f"理论{chip.starting_bonus['theory']}")
        if chip.starting_bonus.get("practical", 0) > 0:
            bonus_text.append(f"实践+{chip.starting_bonus['practical']}")
        if chip.starting_bonus.get("industry", 0) > 0:
            bonus_text.append(f"产业+{chip.starting_bonus['industry']}")
        
        if bonus_text:
            bonus_label = tk.Label(card_frame, text=f"✨ 起始加成: {', '.join(bonus_text)}",
                                  font=('Microsoft YaHei UI', 8),
                                  bg=self.colors['card_bg'], fg=self.colors['accent'])
            bonus_label.pack(anchor='w', pady=(3, 0))
        
        # 特殊能力
        ability_frame = tk.Frame(card_frame, bg='#FFF3E0', relief=tk.SUNKEN, bd=1)
        ability_frame.pack(fill=tk.X, pady=(8, 0))
        
        ability_label = tk.Label(ability_frame, text=f"⭐ 特殊能力: {chip.special_ability}",
                                font=('Microsoft YaHei UI', 9),
                                bg='#FFF3E0', fg='#E65100',
                                wraplength=380, justify=tk.LEFT)
        ability_label.pack(padx=8, pady=6)
        
        # 绑定点击事件
        card_frame.bind("<Button-1>", lambda e, c=chip: self.select_chip(c, card_frame))
        for widget in card_frame.winfo_children():
            widget.bind("<Button-1>", lambda e, c=chip, cf=card_frame: self.select_chip(c, cf))
            for sub_widget in widget.winfo_children():
                sub_widget.bind("<Button-1>", lambda e, c=chip, cf=card_frame: self.select_chip(c, cf))
        
        self.chip_frames[chip.id] = card_frame
    
    def select_chip(self, chip: ChipType, frame: tk.Frame):
        # 重置所有卡片样式
        for chip_id, card_frame in self.chip_frames.items():
            card_frame.config(bg=self.colors['card_bg'], relief=tk.RAISED)
            for widget in card_frame.winfo_children():
                widget.config(bg=self.colors['card_bg'])
        
        # 设置选中样式
        frame.config(bg=self.colors['selected'], relief=tk.SUNKEN)
        for widget in frame.winfo_children():
            if widget.winfo_class() != 'Frame':
                widget.config(bg=self.colors['selected'])
            else:
                # 检查是否是特殊能力的Frame
                if widget.cget('bg') == '#FFF3E0':
                    pass  # 保持特殊颜色
                else:
                    widget.config(bg=self.colors['selected'])
        
        self.selected_chip = chip
        self.confirm_btn.config(state=tk.NORMAL)
    
    def confirm_selection(self):
        if self.selected_chip:
            self.callback(self.selected_chip)
            self.dialog.destroy()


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
        
        # 创建菜单
        self.create_menu()
        
        # 先显示芯片选择对话框，或者直接创建主界面
        # 如果游戏状态没有选择芯片，先显示选择对话框
        if not self.game.chip_type_selected:
            # 延迟显示选择对话框
            self.root.after(100, self.show_chip_selection)
        else:
            self.create_main_layout()
            self.refresh_display()
    
    def show_chip_selection(self):
        ChipTypeSelectionDialog(self.root, self.on_chip_selected)
    
    def on_chip_selected(self, chip_type: ChipType):
        self.game.select_chip_type(chip_type)
        self.create_main_layout()
        self.refresh_display()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # 配置ttk组件样式，确保背景色统一
        style.configure('.', background=self.colors['bg'])
        style.configure('TFrame', background=self.colors['bg'])
        style.configure('TLabel', background=self.colors['bg'], foreground=self.colors['text'])
        style.configure('TButton', padding=6)
        
        # 进度条样式
        style.configure('Theory.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['theory'])
        style.configure('Practical.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['practical'])
        style.configure('Industry.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['industry'])
        style.configure('Tech.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['tech'])
        
        # 配置Scale样式
        style.configure('Horizontal.TScale', background=self.colors['card_bg'])
    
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
        
        # 芯片类型信息区
        self.create_chip_info_panel(left_frame)
        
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
    
    def create_chip_info_panel(self, parent):
        if not self.game.chip_type:
            return
        
        chip = self.game.chip_type
        
        frame = tk.LabelFrame(parent, text="当前主攻方向", bg=self.colors['card_bg'],
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.X, pady=(0, 10))
        
        # 标题
        header_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        header_frame.pack(fill=tk.X, padx=15, pady=10)
        
        icon_label = tk.Label(header_frame, text=chip.icon, font=('Segoe UI Emoji', 28),
                              bg=self.colors['card_bg'])
        icon_label.pack(side=tk.LEFT)
        
        info_frame = tk.Frame(header_frame, bg=self.colors['card_bg'])
        info_frame.pack(side=tk.LEFT, padx=15)
        
        name_label = tk.Label(info_frame, text=chip.name,
                              font=('Microsoft YaHei UI', 13, 'bold'),
                              bg=self.colors['card_bg'], fg=self.colors['text'])
        name_label.pack(anchor='w')
        
        desc_label = tk.Label(info_frame, text=chip.description,
                              font=('Microsoft YaHei UI', 9),
                              bg=self.colors['card_bg'], fg='#666666')
        desc_label.pack(anchor='w')
        
        # 应用领域
        app_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        app_frame.pack(fill=tk.X, padx=15, pady=(0, 5))
        
        app_text = f"📌 应用领域: {', '.join(chip.application_areas)}"
        app_label = tk.Label(app_frame, text=app_text,
                            font=('Microsoft YaHei UI', 9),
                            bg=self.colors['card_bg'], fg='#666666')
        app_label.pack(anchor='w')
        
        # 特殊能力
        ability_frame = tk.Frame(frame, bg='#FFF3E0')
        ability_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        
        ability_text = f"⭐ 特殊能力: {chip.special_ability}"
        ability_label = tk.Label(ability_frame, text=ability_text,
                                font=('Microsoft YaHei UI', 9, 'bold'),
                                bg='#FFF3E0', fg='#E65100')
        ability_label.pack(padx=10, pady=6)
    
    def create_status_bar(self, parent):
        status_frame = tk.Frame(parent, bg=self.colors['card_bg'], relief=tk.RAISED, bd=1)
        status_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 年份
        year_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        year_frame.pack(side=tk.LEFT, padx=20, pady=15)
        tk.Label(year_frame, text="年份", font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack()
        self.year_label = tk.Label(year_frame, text="2000", 
                                   font=('Microsoft YaHei UI', 16, 'bold'),
                                   bg=self.colors['card_bg'], fg=self.colors['accent'])
        self.year_label.pack()
        
        # 分隔线
        sep1 = tk.Frame(status_frame, bg='#e0e0e0', width=1)
        sep1.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
        # 资金
        funding_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        funding_frame.pack(side=tk.LEFT, padx=20, pady=15)
        tk.Label(funding_frame, text="资金 (百万美元)", font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack()
        self.funding_label = tk.Label(funding_frame, text="$100.0M", 
                                      font=('Microsoft YaHei UI', 16, 'bold'),
                                      bg=self.colors['card_bg'], fg=self.colors['accent'])
        self.funding_label.pack()
        
        sep2 = tk.Frame(status_frame, bg='#e0e0e0', width=1)
        sep2.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
        # 声誉
        reputation_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        reputation_frame.pack(side=tk.LEFT, padx=20, pady=15)
        tk.Label(reputation_frame, text="声誉", font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack()
        self.reputation_label = tk.Label(reputation_frame, text="50/100", 
                                         font=('Microsoft YaHei UI', 16, 'bold'),
                                         bg=self.colors['card_bg'], fg=self.colors['accent'])
        self.reputation_label.pack()
        
        sep3 = tk.Frame(status_frame, bg='#e0e0e0', width=1)
        sep3.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
        # 当前工艺节点
        tech_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        tech_frame.pack(side=tk.LEFT, padx=20, pady=15)
        tk.Label(tech_frame, text="当前工艺", font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack()
        self.tech_label = tk.Label(tech_frame, text="180nm", 
                                   font=('Microsoft YaHei UI', 16, 'bold'),
                                   bg=self.colors['card_bg'], fg=self.colors['accent'])
        self.tech_label.pack()
        
        sep4 = tk.Frame(status_frame, bg='#e0e0e0', width=1)
        sep4.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
        # 流片良率
        yield_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        yield_frame.pack(side=tk.LEFT, padx=20, pady=15)
        tk.Label(yield_frame, text="预计良率", font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack()
        self.yield_label = tk.Label(yield_frame, text="85%", 
                                   font=('Microsoft YaHei UI', 16, 'bold'),
                                   bg=self.colors['card_bg'], fg=self.colors['accent'])
        self.yield_label.pack()
    
    def create_core_metrics_panel(self, parent):
        frame = tk.LabelFrame(parent, text="核心能力指标", bg=self.colors['card_bg'], 
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.X, pady=(0, 10))
        
        # 理论水平
        theory_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        theory_frame.pack(fill=tk.X, padx=15, pady=10)
        tk.Label(theory_frame, text="📚 底层理论突破", 
                font=('Microsoft YaHei UI', 10, 'bold'),
                bg=self.colors['card_bg'], fg=self.colors['theory']).pack(side=tk.LEFT)
        self.theory_value = tk.Label(theory_frame, text="30/100", 
                                     font=('Microsoft YaHei UI', 9),
                                     bg=self.colors['card_bg'], fg=self.colors['text'])
        self.theory_value.pack(side=tk.RIGHT)
        
        self.theory_progress = ttk.Progressbar(frame, length=300, mode='determinate', 
                                                style='Theory.Horizontal.TProgressbar')
        self.theory_progress.pack(fill=tk.X, padx=15, pady=(0, 10))
        self.theory_progress['value'] = 30
        
        # 实践水平
        practical_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        practical_frame.pack(fill=tk.X, padx=15, pady=10)
        tk.Label(practical_frame, text="🔬 流片成功率", 
                font=('Microsoft YaHei UI', 10, 'bold'),
                bg=self.colors['card_bg'], fg=self.colors['practical']).pack(side=tk.LEFT)
        self.practical_value = tk.Label(practical_frame, text="30/100", 
                                        font=('Microsoft YaHei UI', 9),
                                        bg=self.colors['card_bg'], fg=self.colors['text'])
        self.practical_value.pack(side=tk.RIGHT)
        
        self.practical_progress = ttk.Progressbar(frame, length=300, mode='determinate',
                                                   style='Practical.Horizontal.TProgressbar')
        self.practical_progress.pack(fill=tk.X, padx=15, pady=(0, 10))
        self.practical_progress['value'] = 30
        
        # 产学研转化
        industry_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        industry_frame.pack(fill=tk.X, padx=15, pady=10)
        tk.Label(industry_frame, text="🤝 产学研转化", 
                font=('Microsoft YaHei UI', 10, 'bold'),
                bg=self.colors['card_bg'], fg=self.colors['industry']).pack(side=tk.LEFT)
        self.industry_value = tk.Label(industry_frame, text="30/100", 
                                       font=('Microsoft YaHei UI', 9),
                                       bg=self.colors['card_bg'], fg=self.colors['text'])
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
        
        tk.Label(next_tech_frame, text="下一代技术:", 
                font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack(side=tk.LEFT)
        self.next_tech_label = tk.Label(next_tech_frame, text="130nm (需要$8.0M)", 
                                        font=('Microsoft YaHei UI', 9),
                                        bg=self.colors['card_bg'], fg=self.colors['text'])
        self.next_tech_label.pack(side=tk.LEFT, padx=10)
        
        # 技术进度条
        tech_progress_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        tech_progress_frame.pack(fill=tk.X, padx=15, pady=10)
        tk.Label(tech_progress_frame, text="技术积累进度:", 
                font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack(side=tk.LEFT)
        self.tech_progress_value = tk.Label(tech_progress_frame, text="0%", 
                                            font=('Microsoft YaHei UI', 9),
                                            bg=self.colors['card_bg'], fg=self.colors['text'])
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
            
            tk.Label(label_frame, text=f"🔬 {area.name}", 
                    font=('Microsoft YaHei UI', 9),
                    bg=self.colors['card_bg'], fg=self.colors['text']).pack(side=tk.LEFT)
            value_label = tk.Label(label_frame, text="0%", 
                                   font=('Microsoft YaHei UI', 9),
                                   bg=self.colors['card_bg'], fg=self.colors['text'])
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
        tk.Label(theory_frame, text="📚 理论研究:", 
                font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['theory']).pack(side=tk.LEFT)
        
        self.theory_slider_var = tk.IntVar(value=30)
        self.theory_slider = ttk.Scale(theory_frame, from_=0, to=100, variable=self.theory_slider_var,
                                        orient=tk.HORIZONTAL, command=self.on_slider_change)
        self.theory_slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        self.theory_slider_label = tk.Label(theory_frame, text="30%", width=5,
                                            font=('Microsoft YaHei UI', 9),
                                            bg=self.colors['card_bg'], fg=self.colors['text'])
        self.theory_slider_label.pack(side=tk.RIGHT)
        
        # 实践研发滑块
        practical_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        practical_frame.pack(fill=tk.X, padx=15, pady=8)
        tk.Label(practical_frame, text="🔬 实践研发:", 
                font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['practical']).pack(side=tk.LEFT)
        
        self.practical_slider_var = tk.IntVar(value=40)
        self.practical_slider = ttk.Scale(practical_frame, from_=0, to=100, variable=self.practical_slider_var,
                                          orient=tk.HORIZONTAL, command=self.on_slider_change)
        self.practical_slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        self.practical_slider_label = tk.Label(practical_frame, text="40%", width=5,
                                               font=('Microsoft YaHei UI', 9),
                                               bg=self.colors['card_bg'], fg=self.colors['text'])
        self.practical_slider_label.pack(side=tk.RIGHT)
        
        # 产学研转化滑块
        industry_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        industry_frame.pack(fill=tk.X, padx=15, pady=8)
        tk.Label(industry_frame, text="🤝 产学研转化:", 
                font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['industry']).pack(side=tk.LEFT)
        
        self.industry_slider_var = tk.IntVar(value=30)
        self.industry_slider = ttk.Scale(industry_frame, from_=0, to=100, variable=self.industry_slider_var,
                                         orient=tk.HORIZONTAL, command=self.on_slider_change)
        self.industry_slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        self.industry_slider_label = tk.Label(industry_frame, text="30%", width=5,
                                              font=('Microsoft YaHei UI', 9),
                                              bg=self.colors['card_bg'], fg=self.colors['text'])
        self.industry_slider_label.pack(side=tk.RIGHT)
        
        # 分配总计和应用按钮
        allocation_control_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        allocation_control_frame.pack(fill=tk.X, padx=15, pady=10)
        
        tk.Label(allocation_control_frame, text="总计:", 
                font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack(side=tk.LEFT)
        self.allocation_total_label = tk.Label(allocation_control_frame, text="100%", 
                                               font=('Microsoft YaHei UI', 12, 'bold'),
                                               bg=self.colors['card_bg'], fg=self.colors['success'])
        self.allocation_total_label.pack(side=tk.LEFT, padx=5)
        
        self.apply_allocation_btn = tk.Button(allocation_control_frame, text="应用分配", 
                                              font=('Microsoft YaHei UI', 9),
                                              bg=self.colors['accent'], fg='white',
                                              padx=15, pady=5,
                                              command=self.apply_allocation)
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
            self.allocation_total_label.config(fg=self.colors['success'])
        else:
            self.allocation_total_label.config(fg=self.colors['danger'])
    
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
        self.next_year_btn = tk.Button(button_frame, text="⏩ 下一年", 
                                       font=('Microsoft YaHei UI', 10, 'bold'),
                                       bg=self.colors['accent'], fg='white',
                                       padx=20, pady=8,
                                       command=self.next_year)
        self.next_year_btn.pack(side=tk.LEFT, padx=5)
        
        # 流片按钮
        self.tape_out_btn = tk.Button(button_frame, text="💎 流片", 
                                      font=('Microsoft YaHei UI', 10, 'bold'),
                                      bg=self.colors['warning'], fg='white',
                                      padx=20, pady=8,
                                      command=self.do_tape_out)
        self.tape_out_btn.pack(side=tk.LEFT, padx=5)
        
        # 升级技术按钮
        self.upgrade_tech_btn = tk.Button(button_frame, text="🚀 升级技术", 
                                          font=('Microsoft YaHei UI', 10, 'bold'),
                                          bg=self.colors['success'], fg='white',
                                          padx=20, pady=8,
                                          command=self.do_upgrade_tech)
        self.upgrade_tech_btn.pack(side=tk.LEFT, padx=5)
        
        # 提示标签
        hint_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        hint_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        self.hint_label = tk.Label(hint_frame, 
                                   text="提示：平衡理论、实践和产学研转化，避免走向极端！",
                                   font=('Microsoft YaHei UI', 9),
                                   bg=self.colors['card_bg'], fg='#666666',
                                   wraplength=400)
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
        self.stats_label = tk.Label(frame, text=stats_text, 
                                    font=('Microsoft YaHei UI', 9),
                                    bg=self.colors['card_bg'], fg=self.colors['text'])
        self.stats_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # 游戏状态
        self.game_status_label = tk.Label(frame, text="游戏进行中...", 
                                          font=('Microsoft YaHei UI', 9),
                                          bg=self.colors['card_bg'], fg=self.colors['text'])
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
            cost = self.game.get_upgrade_cost()
            msg = (f"升级到 {next_tech.name} 需要:\n"
                  f"- 资金: ${cost:.1f}M\n"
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
            cost = self.game.get_upgrade_cost()
            if cost < next_tech.development_cost:
                self.next_tech_label.config(text=f"{next_tech.name} (折扣价${cost:.1f}M, 原价${next_tech.development_cost:.1f}M)")
            else:
                self.next_tech_label.config(text=f"{next_tech.name} (需要${cost:.1f}M)")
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
                f"- 主攻芯片: {self.game.chip_type.name if self.game.chip_type else '未选择'}\n"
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
                f"- 主攻芯片: {self.game.chip_type.name if self.game.chip_type else '未选择'}\n"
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
            # 清除当前界面
            for widget in self.root.winfo_children():
                widget.destroy()
            
            # 重新初始化
            self.game = GameState()
            self.create_menu()
            self.root.after(100, self.show_chip_selection)
    
    def show_help(self):
        help_text = """
📖 芯片产业生态沙盒模拟 - 游戏说明

🎯 游戏目标：
从零开始建设一所微电子学院，在"流片成功率"、"产学研转化"
与"底层理论突破"之间寻找极限平衡，最终达到2nm工艺，
并使三项核心指标均达到80以上。

🎮 游戏流程：
1. 开始新游戏时，选择你的主攻芯片方向
2. 每年调整资源分配（理论/实践/产业）
3. 点击"下一年"推进时间
4. 适时进行流片获取资金和经验
5. 及时升级技术跟上时代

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

💎 8种芯片类型：
1. CPU - 均衡型，三项指标均衡增长
2. GPU - 偏理论，2010年后AI热潮收入大增
3. FPGA - 偏实践，技术升级成本-15%
4. MCU - 偏产业，市场广阔收入+15%
5. AI加速芯片 - 高理论，理论>80时技术进展翻倍
6. 存储芯片 - 高实践，流片成功率+5%
7. 通信芯片 - 均衡，国家战略拨款概率+50%
8. 射频芯片 - 极高实践，声誉增长+20%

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
- 选择适合你的芯片类型
- 早期注重基础，适度投资理论
- 中期开始流片，但不要忽视理论积累
- 保持产学研转化以确保稳定收入
- 在技术积累达到100%且理论足够时及时升级

祝你好运！🚀
"""
        messagebox.showinfo("游戏说明", help_text)
    
    def show_about(self):
        about_text = """
芯片产业生态沙盒模拟 v2.0

一款关于微电子学院建设与芯片产业发展的策略模拟游戏。

新增功能：
- 8种芯片类型选择，每种有独特特性
- 改进的GUI界面，修复颜色冲突问题
- 更丰富的游戏机制和平衡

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
    
    # 设置默认背景色
    root.configure(bg='#f5f5f5')
    
    app = ChipSimulatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
