import tkinter as tk
from tkinter import ttk, messagebox
from models import GameState, TECHNOLOGY_LEVELS, RESEARCH_AREAS, CHIP_TYPES, ChipDevelopment, ChipType

class ChipSimulatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("芯片产业生态沙盒模拟")
        self.root.geometry("1500x950")
        self.root.minsize(1300, 850)
        
        self.game = GameState()
        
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
            'primary_chip': '#E3F2FD',
            'secondary_chip': '#F5F5F5',
            'locked_chip': '#E0E0E0',
        }
        
        self.setup_styles()
        self.create_menu()
        self.create_main_layout()
        self.refresh_display()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('.', background=self.colors['bg'])
        style.configure('TFrame', background=self.colors['bg'])
        style.configure('TLabel', background=self.colors['bg'], foreground=self.colors['text'])
        style.configure('TButton', padding=6)
        
        style.configure('Theory.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['theory'])
        style.configure('Practical.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['practical'])
        style.configure('Industry.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['industry'])
        style.configure('Tech.Horizontal.TProgressbar', 
                        troughcolor='#e0e0e0', background=self.colors['tech'])
        
        style.configure('Horizontal.TScale', background=self.colors['card_bg'])
    
    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="新游戏", command=self.new_game)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.root.quit)
        
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="帮助", menu=help_menu)
        help_menu.add_command(label="游戏说明", command=self.show_help)
        help_menu.add_command(label="关于", command=self.show_about)
    
    def create_main_layout(self):
        main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.create_status_bar(main_frame)
        
        content_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        content_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        left_frame = tk.Frame(content_frame, bg=self.colors['bg'])
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        self.create_core_metrics_panel(left_frame)
        self.create_tech_panel(left_frame)
        self.create_research_panel(left_frame)
        
        middle_frame = tk.Frame(content_frame, bg=self.colors['bg'])
        middle_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.create_chips_panel(middle_frame)
        
        right_frame = tk.Frame(content_frame, bg=self.colors['bg'])
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        self.create_allocation_panel(right_frame)
        self.create_action_panel(right_frame)
        self.create_log_panel(right_frame)
        
        self.create_bottom_status(main_frame)
    
    def create_status_bar(self, parent):
        status_frame = tk.Frame(parent, bg=self.colors['card_bg'], relief=tk.RAISED, bd=1)
        status_frame.pack(fill=tk.X, pady=(0, 10))
        
        year_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        year_frame.pack(side=tk.LEFT, padx=20, pady=15)
        tk.Label(year_frame, text="年份", font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack()
        self.year_label = tk.Label(year_frame, text="2000", 
                                   font=('Microsoft YaHei UI', 16, 'bold'),
                                   bg=self.colors['card_bg'], fg=self.colors['accent'])
        self.year_label.pack()
        
        sep1 = tk.Frame(status_frame, bg='#e0e0e0', width=1)
        sep1.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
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
        
        unlocked_count = len(self.game.get_unlocked_chips())
        chips_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        chips_frame.pack(side=tk.LEFT, padx=20, pady=15)
        tk.Label(chips_frame, text="已解锁芯片", font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack()
        self.chips_count_label = tk.Label(chips_frame, text=f"{unlocked_count}/8", 
                                          font=('Microsoft YaHei UI', 16, 'bold'),
                                          bg=self.colors['card_bg'], fg=self.colors['accent'])
        self.chips_count_label.pack()
        
        sep4 = tk.Frame(status_frame, bg='#e0e0e0', width=1)
        sep4.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
        primary = self.game.get_primary_chip()
        current_tech = primary.get_current_tech() if primary else TECHNOLOGY_LEVELS[0]
        yield_rate = self.game.get_yield_rate()
        
        tech_frame = tk.Frame(status_frame, bg=self.colors['card_bg'])
        tech_frame.pack(side=tk.LEFT, padx=20, pady=15)
        tk.Label(tech_frame, text=f"主推工艺 ({primary.chip_type.icon if primary else ''})", 
                font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack()
        self.tech_label = tk.Label(tech_frame, text=f"{current_tech.name} | 良率 {yield_rate*100:.1f}%", 
                                   font=('Microsoft YaHei UI', 14, 'bold'),
                                   bg=self.colors['card_bg'], fg=self.colors['accent'])
        self.tech_label.pack()
    
    def create_core_metrics_panel(self, parent):
        frame = tk.LabelFrame(parent, text="核心能力指标", bg=self.colors['card_bg'], 
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.X, pady=(0, 10))
        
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
        
        next_tech_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        next_tech_frame.pack(fill=tk.X, padx=15, pady=10)
        
        tk.Label(next_tech_frame, text="下一代技术:", 
                font=('Microsoft YaHei UI', 9),
                bg=self.colors['card_bg'], fg=self.colors['text']).pack(side=tk.LEFT)
        self.next_tech_label = tk.Label(next_tech_frame, text="130nm (需要$8.0M)", 
                                        font=('Microsoft YaHei UI', 9),
                                        bg=self.colors['card_bg'], fg=self.colors['text'])
        self.next_tech_label.pack(side=tk.LEFT, padx=10)
        
        tech_progress_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        tech_progress_frame.pack(fill=tk.X, padx=15, pady=10)
        tk.Label(tech_progress_frame, text="主推芯片技术积累:", 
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
    
    def create_chips_panel(self, parent):
        frame = tk.LabelFrame(parent, text="芯片研发管理 (点击设为主推，可随时切换)", 
                              bg=self.colors['card_bg'],
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        header_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        header_frame.pack(fill=tk.X, padx=15, pady=10)
        
        tk.Label(header_frame, text="🔓 已解锁芯片:", 
                font=('Microsoft YaHei UI', 9, 'bold'),
                bg=self.colors['card_bg'], fg=self.colors['success']).pack(side=tk.LEFT)
        
        self.unlock_btn = tk.Button(header_frame, text="🔓 解锁新芯片 ($15M)", 
                                    font=('Microsoft YaHei UI', 9),
                                    bg=self.colors['warning'], fg='white',
                                    padx=15, pady=5,
                                    command=self.show_unlock_dialog)
        self.unlock_btn.pack(side=tk.RIGHT)
        
        self.chips_container = tk.Frame(frame, bg=self.colors['card_bg'])
        self.chips_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.chip_card_widgets = {}
        
        self.refresh_chips_panel()
    
    def refresh_chips_panel(self):
        for widget in self.chips_container.winfo_children():
            widget.destroy()
        
        self.chip_card_widgets = {}
        
        unlocked_chips = self.game.get_unlocked_chips()
        
        for i, development in enumerate(unlocked_chips):
            row = i // 2
            col = i % 2
            
            card = self.create_chip_card(development, row, col)
            self.chip_card_widgets[development.chip_type.id] = card
    
    def create_chip_card(self, development: ChipDevelopment, row: int, col: int):
        chip = development.chip_type
        is_primary = (development.chip_type.id == self.game.primary_chip_id)
        
        if is_primary:
            bg_color = self.colors['primary_chip']
            border_color = self.colors['accent']
        else:
            bg_color = self.colors['secondary_chip']
            border_color = '#BDBDBD'
        
        card_frame = tk.Frame(self.chips_container, bg=bg_color, 
                              relief=tk.SUNKEN if is_primary else tk.RAISED, 
                              bd=3 if is_primary else 1)
        card_frame.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")
        
        self.chips_container.grid_columnconfigure(col, weight=1)
        self.chips_container.grid_rowconfigure(row, weight=1)
        
        header_frame = tk.Frame(card_frame, bg=bg_color)
        header_frame.pack(fill=tk.X, padx=10, pady=8)
        
        icon_label = tk.Label(header_frame, text=chip.icon, 
                             font=('Segoe UI Emoji', 20),
                             bg=bg_color)
        icon_label.pack(side=tk.LEFT)
        
        info_frame = tk.Frame(header_frame, bg=bg_color)
        info_frame.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
        
        name_frame = tk.Frame(info_frame, bg=bg_color)
        name_frame.pack(fill=tk.X)
        
        name_label = tk.Label(name_frame, text=chip.name,
                             font=('Microsoft YaHei UI', 10, 'bold'),
                             bg=bg_color, fg=self.colors['text'])
        name_label.pack(side=tk.LEFT)
        
        if is_primary:
            primary_tag = tk.Label(name_frame, text=" ⭐ 主推",
                                  font=('Microsoft YaHei UI', 8, 'bold'),
                                  bg=self.colors['accent'], fg='white',
                                  padx=5, pady=1)
            primary_tag.pack(side=tk.LEFT, padx=5)
        
        stats_frame = tk.Frame(info_frame, bg=bg_color)
        stats_frame.pack(fill=tk.X, pady=(3, 0))
        
        tech_text = f"工艺: {development.get_current_tech().name}"
        tech_label = tk.Label(stats_frame, text=tech_text,
                             font=('Microsoft YaHei UI', 8),
                             bg=bg_color, fg=self.colors['text'])
        tech_label.pack(side=tk.LEFT)
        
        proficiency_text = f" | 熟练度: {development.proficiency:.0f}/100"
        proficiency_label = tk.Label(stats_frame, text=proficiency_text,
                                     font=('Microsoft YaHei UI', 8),
                                     bg=bg_color, fg=self.colors['text'])
        proficiency_label.pack(side=tk.LEFT)
        
        tapeout_text = f" | 流片: {development.successful_tapes_out}/{development.total_tapes_out}"
        tapeout_label = tk.Label(stats_frame, text=tapeout_text,
                                 font=('Microsoft YaHei UI', 8),
                                 bg=bg_color, fg=self.colors['text'])
        tapeout_label.pack(side=tk.LEFT)
        
        progress_frame = tk.Frame(card_frame, bg=bg_color)
        progress_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(progress_frame, text="技术积累:",
                font=('Microsoft YaHei UI', 8),
                bg=bg_color, fg=self.colors['text']).pack(side=tk.LEFT)
        
        progress_value = tk.Label(progress_frame, text=f"{development.tech_progress:.1f}%",
                                  font=('Microsoft YaHei UI', 8, 'bold'),
                                  bg=bg_color, fg=self.colors['accent'])
        progress_value.pack(side=tk.RIGHT)
        
        progress_bar = ttk.Progressbar(card_frame, mode='determinate',
                                       style='Tech.Horizontal.TProgressbar')
        progress_bar.pack(fill=tk.X, padx=10, pady=(0, 8))
        progress_bar['value'] = development.tech_progress
        
        ability_frame = tk.Frame(card_frame, bg='#FFF8E1')
        ability_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        ability_text = f"⭐ {chip.special_ability}"
        ability_label = tk.Label(ability_frame, text=ability_text,
                                font=('Microsoft YaHei UI', 8),
                                bg='#FFF8E1', fg='#E65100',
                                wraplength=350)
        ability_label.pack(padx=8, pady=5)
        
        if not is_primary:
            switch_btn = tk.Button(card_frame, text="🔄 设为主推",
                                  font=('Microsoft YaHei UI', 9),
                                  bg=self.colors['accent'], fg='white',
                                  padx=15, pady=3,
                                  command=lambda cid=chip.id: self.switch_primary_chip(cid))
            switch_btn.pack(pady=(0, 10))
        
        def on_card_click(event, cid=chip.id):
            if not is_primary:
                self.switch_primary_chip(cid)
        
        card_frame.bind("<Button-1>", on_card_click)
        for widget in card_frame.winfo_children():
            if widget.winfo_class() != 'Button':
                widget.bind("<Button-1>", on_card_click)
        
        return {
            'frame': card_frame,
            'progress_bar': progress_bar,
            'progress_value': progress_value,
        }
    
    def switch_primary_chip(self, chip_id: str):
        if self.game.game_over:
            return
        
        if self.game.set_primary_chip(chip_id):
            self.refresh_display()
            messagebox.showinfo("切换成功", f"已将 {self.game.chip_developments[chip_id].chip_type.name} 设为主推方向！")
    
    def show_unlock_dialog(self):
        if self.game.game_over:
            return
        
        locked_chips = self.game.get_locked_chips()
        if not locked_chips:
            messagebox.showinfo("已全部解锁", "恭喜！所有芯片类型都已解锁！")
            return
        
        if self.game.funding < 15.0:
            messagebox.showwarning("资金不足", f"解锁新芯片需要 $15M，当前资金: ${self.game.funding:.1f}M")
            return
        
        if self.game.theory_level < 25:
            messagebox.showwarning("理论不足", f"解锁新芯片需要理论水平 >= 25，当前: {self.game.theory_level:.1f}")
            return
        
        if self.game.practical_level < 20:
            messagebox.showwarning("实践不足", f"解锁新芯片需要实践水平 >= 20，当前: {self.game.practical_level:.1f}")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("解锁新芯片")
        dialog.geometry("700x500")
        dialog.transient(self.root)
        dialog.grab_set()
        
        header = tk.Frame(dialog, bg=self.colors['bg'])
        header.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(header, text="🔓 选择要解锁的芯片类型",
                font=('Microsoft YaHei UI', 14, 'bold'),
                bg=self.colors['bg'], fg=self.colors['accent']).pack()
        
        hint_text = f"解锁费用: $15M | 当前资金: ${self.game.funding:.1f}M"
        tk.Label(header, text=hint_text,
                font=('Microsoft YaHei UI', 10),
                bg=self.colors['bg'], fg=self.colors['text']).pack(pady=(5, 0))
        
        container = tk.Frame(dialog, bg=self.colors['bg'])
        container.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        for i, development in enumerate(locked_chips):
            chip = development.chip_type
            row = i // 2
            col = i % 2
            
            card = tk.Frame(container, bg=self.colors['locked_chip'],
                           relief=tk.RAISED, bd=1)
            card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")
            
            container.grid_columnconfigure(col, weight=1)
            container.grid_rowconfigure(row, weight=1)
            
            header_frame = tk.Frame(card, bg=self.colors['locked_chip'])
            header_frame.pack(fill=tk.X, padx=10, pady=8)
            
            tk.Label(header_frame, text=chip.icon,
                    font=('Segoe UI Emoji', 18),
                    bg=self.colors['locked_chip']).pack(side=tk.LEFT)
            
            info_frame = tk.Frame(header_frame, bg=self.colors['locked_chip'])
            info_frame.pack(side=tk.LEFT, padx=8)
            
            tk.Label(info_frame, text=chip.name,
                    font=('Microsoft YaHei UI', 10, 'bold'),
                    bg=self.colors['locked_chip'], fg=self.colors['text']).pack(anchor='w')
            
            tk.Label(info_frame, text=f"难度: {chip.difficulty}",
                    font=('Microsoft YaHei UI', 8),
                    bg=self.colors['locked_chip'], fg='#666666').pack(anchor='w')
            
            desc_frame = tk.Frame(card, bg=self.colors['locked_chip'])
            desc_frame.pack(fill=tk.X, padx=10, pady=5)
            
            tk.Label(desc_frame, text=chip.description,
                    font=('Microsoft YaHei UI', 8),
                    bg=self.colors['locked_chip'], fg=self.colors['text'],
                    wraplength=300).pack(anchor='w')
            
            tk.Label(desc_frame, text=f"应用: {', '.join(chip.application_areas)}",
                    font=('Microsoft YaHei UI', 8),
                    bg=self.colors['locked_chip'], fg='#666666').pack(anchor='w', pady=(3, 0))
            
            ability_frame = tk.Frame(card, bg='#FFF8E1')
            ability_frame.pack(fill=tk.X, padx=10, pady=5)
            
            tk.Label(ability_frame, text=f"⭐ {chip.special_ability}",
                    font=('Microsoft YaHei UI', 8),
                    bg='#FFF8E1', fg='#E65100',
                    wraplength=300).pack(padx=8, pady=5)
            
            unlock_btn = tk.Button(card, text=f"🔓 解锁 ($15M)",
                                  font=('Microsoft YaHei UI', 9),
                                  bg=self.colors['success'], fg='white',
                                  padx=20, pady=5,
                                  command=lambda cid=chip.id, d=dialog: self.unlock_chip(cid, d))
            unlock_btn.pack(pady=10)
        
        btn_frame = tk.Frame(dialog, bg=self.colors['bg'])
        btn_frame.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Button(btn_frame, text="取消",
                 font=('Microsoft YaHei UI', 10),
                 padx=20, pady=5,
                 command=dialog.destroy).pack(side=tk.RIGHT)
    
    def unlock_chip(self, chip_id: str, dialog: tk.Toplevel):
        if self.game.unlock_chip(chip_id):
            dialog.destroy()
            self.refresh_display()
            chip = self.game.chip_developments[chip_id].chip_type
            messagebox.showinfo("解锁成功", f"成功解锁 {chip.icon} {chip.name}！\n\n特殊能力: {chip.special_ability}")
    
    def create_allocation_panel(self, parent):
        frame = tk.LabelFrame(parent, text="资源分配 (总和必须为100%)", bg=self.colors['card_bg'],
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.X, pady=(0, 10))
        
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
        frame = tk.LabelFrame(parent, text="操作面板 (针对主推芯片)", bg=self.colors['card_bg'],
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.X, pady=(0, 10))
        
        button_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        button_frame.pack(fill=tk.X, padx=15, pady=15)
        
        self.next_year_btn = tk.Button(button_frame, text="⏩ 下一年", 
                                       font=('Microsoft YaHei UI', 10, 'bold'),
                                       bg=self.colors['accent'], fg='white',
                                       padx=20, pady=8,
                                       command=self.next_year)
        self.next_year_btn.pack(side=tk.LEFT, padx=5)
        
        self.tape_out_btn = tk.Button(button_frame, text="💎 流片", 
                                      font=('Microsoft YaHei UI', 10, 'bold'),
                                      bg=self.colors['warning'], fg='white',
                                      padx=20, pady=8,
                                      command=self.do_tape_out)
        self.tape_out_btn.pack(side=tk.LEFT, padx=5)
        
        self.upgrade_tech_btn = tk.Button(button_frame, text="🚀 升级技术", 
                                          font=('Microsoft YaHei UI', 10, 'bold'),
                                          bg=self.colors['success'], fg='white',
                                          padx=20, pady=8,
                                          command=self.do_upgrade_tech)
        self.upgrade_tech_btn.pack(side=tk.LEFT, padx=5)
        
        hint_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        hint_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        self.hint_label = tk.Label(hint_frame, 
                                   text="💡 提示：主推芯片获得更多资源，其他芯片也会缓慢发展。可随时切换主推方向！",
                                   font=('Microsoft YaHei UI', 9),
                                   bg=self.colors['card_bg'], fg='#666666',
                                   wraplength=400)
        self.hint_label.pack(side=tk.LEFT)
    
    def create_log_panel(self, parent):
        frame = tk.LabelFrame(parent, text="事件日志", bg=self.colors['card_bg'],
                              font=('Microsoft YaHei UI', 10, 'bold'), fg=self.colors['accent'])
        frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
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
        
        stats_text = (
            f"总流片次数: {self.game.stats['total_tapes_out']} | "
            f"成功流片: {self.game.stats['successful_tapes_out']} | "
            f"技术突破: {self.game.stats['tech_breakthroughs']} | "
            f"产业合作: {self.game.stats['industry_partners']}"
        )
        self.stats_label = tk.Label(frame, text=stats_text, 
                                    font=('Microsoft YaHei UI', 9),
                                    bg=self.colors['card_bg'], fg=self.colors['text'])
        self.stats_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        primary = self.game.get_primary_chip()
        if primary:
            status_text = f"主推: {primary.chip_type.icon} {primary.chip_type.name} | 游戏进行中..."
        else:
            status_text = "游戏进行中..."
        
        self.game_status_label = tk.Label(frame, text=status_text, 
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
            primary = self.game.get_primary_chip()
            if primary:
                cost = primary.get_current_tech().development_cost * 0.5
                messagebox.showwarning("无法流片", 
                    f"{primary.chip_type.name} 流片需要:\n"
                    f"- 资金: ${cost:.1f}M\n"
                    f"- 实践水平: >= 20\n\n"
                    f"当前状态:\n"
                    f"- 资金: ${self.game.funding:.1f}M\n"
                    f"- 实践水平: {self.game.practical_level:.1f}")
            return
        
        self.game.tape_out()
        self.refresh_display()
    
    def do_upgrade_tech(self):
        if self.game.game_over:
            return
        
        if not self.game.can_upgrade_tech():
            primary = self.game.get_primary_chip()
            if primary:
                if primary.tech_index >= len(TECHNOLOGY_LEVELS) - 1:
                    messagebox.showinfo("技术已达顶峰", f"{primary.chip_type.name} 已达到最先进的2nm工艺！")
                    return
                
                next_tech = TECHNOLOGY_LEVELS[primary.tech_index + 1]
                cost = primary.get_upgrade_cost()
                msg = (f"{primary.chip_type.name} 升级到 {next_tech.name} 需要:\n"
                      f"- 资金: ${cost:.1f}M\n"
                      f"- 理论水平: >= {primary.chip_type.required_theory_threshold}\n"
                      f"- 实践水平: >= {primary.chip_type.required_practical_threshold}\n"
                      f"- 技术积累: 100%\n\n"
                      f"当前状态:\n"
                      f"- 资金: ${self.game.funding:.1f}M\n"
                      f"- 理论水平: {self.game.theory_level:.1f}\n"
                      f"- 实践水平: {self.game.practical_level:.1f}\n"
                      f"- 技术积累: {primary.tech_progress:.1f}%")
                messagebox.showwarning("无法升级", msg)
            return
        
        self.game.upgrade_technology()
        self.refresh_display()
    
    def refresh_display(self):
        self.year_label.config(text=str(self.game.year))
        self.funding_label.config(text=f"${self.game.funding:.1f}M")
        self.reputation_label.config(text=f"{self.game.reputation:.0f}/100")
        
        unlocked_count = len(self.game.get_unlocked_chips())
        self.chips_count_label.config(text=f"{unlocked_count}/8")
        
        primary = self.game.get_primary_chip()
        if primary:
            current_tech = primary.get_current_tech()
            yield_rate = primary.get_yield_rate(self.game.theory_level, self.game.practical_level)
            self.tech_label.config(text=f"{current_tech.name} | 良率 {yield_rate*100:.1f}%")
        
        self.theory_value.config(text=f"{self.game.theory_level:.1f}/100")
        self.theory_progress['value'] = self.game.theory_level
        
        self.practical_value.config(text=f"{self.game.practical_level:.1f}/100")
        self.practical_progress['value'] = self.game.practical_level
        
        self.industry_value.config(text=f"{self.game.industry_integration:.1f}/100")
        self.industry_progress['value'] = self.game.industry_integration
        
        if primary:
            for i, label in enumerate(self.tech_roadmap_labels):
                if i < primary.tech_index:
                    label.config(bg=self.colors['success'], fg='white')
                elif i == primary.tech_index:
                    label.config(bg=self.colors['accent'], fg='white', relief=tk.SUNKEN)
                else:
                    label.config(bg='#e0e0e0', fg='#666666', relief=tk.RAISED)
            
            if primary.tech_index < len(TECHNOLOGY_LEVELS) - 1:
                next_tech = TECHNOLOGY_LEVELS[primary.tech_index + 1]
                cost = primary.get_upgrade_cost()
                if cost < next_tech.development_cost:
                    self.next_tech_label.config(text=f"{next_tech.name} (折扣价${cost:.1f}M)")
                else:
                    self.next_tech_label.config(text=f"{next_tech.name} (需要${cost:.1f}M)")
            else:
                self.next_tech_label.config(text="已达最高工艺水平！")
            
            self.tech_progress_value.config(text=f"{primary.tech_progress:.1f}%")
            self.tech_progress_bar['value'] = primary.tech_progress
        
        for area_name, widgets in self.research_progress_bars.items():
            progress = self.game.research_progress[area_name]
            widgets['label'].config(text=f"{progress:.1f}%")
            widgets['bar']['value'] = progress
        
        self.refresh_chips_panel()
        
        stats_text = (
            f"总流片次数: {self.game.stats['total_tapes_out']} | "
            f"成功流片: {self.game.stats['successful_tapes_out']} | "
            f"技术突破: {self.game.stats['tech_breakthroughs']} | "
            f"产业合作: {self.game.stats['industry_partners']}"
        )
        self.stats_label.config(text=stats_text)
        
        if primary:
            status_text = f"主推: {primary.chip_type.icon} {primary.chip_type.name}"
            if self.game.game_over:
                status_text += " | 游戏已结束"
            else:
                status_text += " | 游戏进行中..."
            self.game_status_label.config(text=status_text)
        
        self.update_log()
        self.update_button_states()
    
    def update_log(self):
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        
        for log_entry in reversed(self.game.event_log):
            if "✅" in log_entry or "🚀" in log_entry or "🎉" in log_entry or "🤝" in log_entry or "⚡" in log_entry or "🔓" in log_entry or "🔄" in log_entry:
                self.log_text.insert(tk.END, log_entry + "\n", 'success')
            elif "❌" in log_entry or "💀" in log_entry or "⚠️" in log_entry or "📉" in log_entry:
                self.log_text.insert(tk.END, log_entry + "\n", 'danger')
            else:
                self.log_text.insert(tk.END, log_entry + "\n", 'normal')
        
        self.log_text.tag_configure('success', foreground=self.colors['success'])
        self.log_text.tag_configure('danger', foreground=self.colors['danger'])
        self.log_text.tag_configure('normal', foreground=self.colors['text'])
        
        self.log_text.config(state=tk.DISABLED)
        self.log_text.see(tk.END)
    
    def update_button_states(self):
        if self.game.can_tape_out():
            primary = self.game.get_primary_chip()
            if primary:
                cost = primary.get_current_tech().development_cost * 0.5
                self.tape_out_btn.config(text=f"💎 流片 (${cost:.1f}M)")
        else:
            self.tape_out_btn.config(text="💎 流片 (条件不足)")
        
        if self.game.can_upgrade_tech():
            primary = self.game.get_primary_chip()
            if primary and primary.tech_index < len(TECHNOLOGY_LEVELS) - 1:
                next_tech = TECHNOLOGY_LEVELS[primary.tech_index + 1]
                self.upgrade_tech_btn.config(text=f"🚀 升级到 {next_tech.name}")
        else:
            primary = self.game.get_primary_chip()
            if primary and primary.tech_index >= len(TECHNOLOGY_LEVELS) - 1:
                self.upgrade_tech_btn.config(text="🚀 已达最高工艺")
            else:
                self.upgrade_tech_btn.config(text="🚀 升级技术 (条件不足)")
        
        locked_count = len(self.game.get_locked_chips())
        if locked_count > 0:
            self.unlock_btn.config(text=f"🔓 解锁新芯片 ($15M) - 剩余{locked_count}种")
        else:
            self.unlock_btn.config(text="✅ 已全部解锁")
    
    def show_game_over(self):
        if self.game.game_won:
            unlocked_chips = self.game.get_unlocked_chips()
            chip_details = "\n".join([
                f"  - {cd.chip_type.icon} {cd.chip_type.name}: {cd.get_current_tech().name}"
                for cd in unlocked_chips
            ])
            
            msg = (
                "🏆 恭喜获胜！\n\n"
                "你成功建立了世界一流的微电子学院！\n\n"
                f"最终统计:\n"
                f"- 年份: {self.game.year}\n"
                f"- 解锁芯片: {len(unlocked_chips)}/8\n"
                f"- 最终工艺: 全部达到2nm\n"
                f"- 理论水平: {self.game.theory_level:.1f}\n"
                f"- 实践能力: {self.game.practical_level:.1f}\n"
                f"- 产学研转化: {self.game.industry_integration:.1f}\n"
                f"- 总流片次数: {self.game.stats['total_tapes_out']}\n"
                f"- 成功流片: {self.game.stats['successful_tapes_out']}\n"
                f"- 技术突破: {self.game.stats['tech_breakthroughs']}\n"
                f"- 产业合作: {self.game.stats['industry_partners']}\n\n"
                f"各芯片最终工艺:\n{chip_details}"
            )
            messagebox.showinfo("游戏胜利！", msg)
        else:
            msg = (
                f"💀 游戏结束\n\n"
                f"{self.game.lose_reason}\n\n"
                f"最终统计:\n"
                f"- 年份: {self.game.year}\n"
                f"- 解锁芯片: {len(self.game.get_unlocked_chips())}/8\n"
                f"- 资金: ${self.game.funding:.1f}M\n"
                f"- 理论水平: {self.game.theory_level:.1f}\n"
                f"- 实践能力: {self.game.practical_level:.1f}\n"
                f"- 产学研转化: {self.game.industry_integration:.1f}"
            )
            messagebox.showinfo("游戏结束", msg)
        
        self.next_year_btn.config(state=tk.DISABLED)
        self.tape_out_btn.config(state=tk.DISABLED)
        self.upgrade_tech_btn.config(state=tk.DISABLED)
        self.apply_allocation_btn.config(state=tk.DISABLED)
        self.unlock_btn.config(state=tk.DISABLED)
        
        self.game_status_label.config(text="游戏已结束 - 点击'文件'->'新游戏'重新开始")
    
    def new_game(self):
        result = messagebox.askyesno("新游戏", "确定要开始新游戏吗？当前进度将丢失。")
        if result:
            for widget in self.root.winfo_children():
                widget.destroy()
            
            self.game = GameState()
            self.create_menu()
            self.create_main_layout()
            self.refresh_display()
    
    def show_help(self):
        help_text = """
📖 芯片产业生态沙盒模拟 - 游戏说明

🎯 游戏目标：
建设一所世界一流的微电子学院，解锁至少5种芯片类型，
并使所有已解锁芯片都达到2nm工艺，同时三项核心指标均达到80以上。

🎮 游戏核心机制：

【多芯片并行发展】
- 初始解锁: CPU和MCU两种芯片
- 可随时解锁新芯片 (需要$15M + 理论>=25 + 实践>=20)
- 最多可解锁8种不同类型的芯片

【主推芯片机制】
- 选择一个芯片作为"主推"方向，获得资源倾斜
- 主推芯片的特殊能力会生效
- 可随时切换主推方向（点击芯片卡片即可）
- 其他芯片也会缓慢发展（约为主推的30%速度）

【8种芯片类型】

1. 🖥️ CPU - 通用处理器
   - 偏向: 均衡
   - 特性: 三项指标均衡发展
   - 特殊: 均衡发展 - 三项指标增长更稳定
   - 难度: 中等

2. 🎮 GPU - 图形处理器
   - 偏向: 偏理论
   - 特性: 2010年后AI热潮收入大增
   - 特殊: AI热潮 - 2010年后收入额外+20%
   - 难度: 中等

3. ⚙️ FPGA - 可编程逻辑
   - 偏向: 偏实践
   - 特性: 技术升级成本更低
   - 特殊: 快速迭代 - 技术升级成本-15%
   - 难度: 较难

4. 🔌 MCU - 微控制器
   - 偏向: 偏产业
   - 特性: 市场广阔收入高
   - 特殊: 市场广阔 - 收入额外+15%
   - 难度: 简单

5. 🧠 AI加速芯片
   - 偏向: 高理论
   - 特性: 理论>80时技术进展翻倍
   - 特殊: 突破型 - 理论>80时技术进展翻倍
   - 难度: 困难

6. 💾 存储芯片
   - 偏向: 高实践
   - 特性: 流片成功率更高
   - 特殊: 产能为王 - 流片成功率+5%
   - 难度: 中等

7. 📡 通信芯片
   - 偏向: 均衡
   - 特性: 国家战略扶持
   - 特殊: 国家战略 - 政府拨款概率+50%
   - 难度: 中等

8. 📻 射频芯片
   - 偏向: 极高实践
   - 特性: 技术壁垒高，声誉增长快
   - 特殊: 技术壁垒 - 声誉增长+20%
   - 难度: 困难

【玩法策略】
1. 选择适合你的初始主推芯片（CPU或MCU）
2. 每年调整资源分配，平衡理论/实践/产业
3. 适时进行流片获取资金和经验
4. 积累足够资源后解锁更多芯片类型
5. 可随时切换主推方向，灵活发展
6. 所有已解锁芯片都需要发展到2nm工艺

【游戏技巧】
- 早期用MCU或CPU积累资金和经验
- 中期解锁更多芯片类型，获得多样性奖励
- 根据市场需求切换主推方向
- 保持理论水平以避免技术断代
- 每个芯片都有熟练度，流片越多熟练度越高

【胜利条件】
- 解锁至少5种芯片类型
- 所有已解锁芯片都达到2nm工艺
- 理论水平 >= 80
- 实践水平 >= 80
- 产学研转化 >= 80

祝你好运！🚀
"""
        messagebox.showinfo("游戏说明", help_text)
    
    def show_about(self):
        about_text = """
芯片产业生态沙盒模拟 v3.0

全新多芯片并行发展机制！

新增功能：
- 8种芯片类型，可随时切换主推方向
- 芯片解锁系统，最多解锁8种芯片
- 多芯片并行发展，主推芯片获得更多资源
- 每个芯片独立的熟练度和技术进度
- 芯片卡片展示，直观管理所有芯片

游戏机制：
- 主推芯片：资源倾斜，特殊能力生效
- 其他芯片：缓慢发展（约30%速度）
- 随时切换：点击芯片卡片即可设为主推
- 多样性奖励：解锁芯片越多，收入越高

在游戏中，你需要平衡：
- 🔬 流片成功率（实践能力）
- 📚 底层理论突破（研发能力）
- 🤝 产学研转化（产业合作）

避免：
- 资金耗尽
- 理论停滞
- 工艺断代

目标：解锁5种以上芯片，全部达到2nm工艺！

使用 Python + tkinter 开发
"""
        messagebox.showinfo("关于", about_text)


def main():
    root = tk.Tk()
    root.configure(bg='#f5f5f5')
    
    app = ChipSimulatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
