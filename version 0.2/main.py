from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog
from tkinter.scrolledtext import ScrolledText
from pystray import Icon, Menu, MenuItem
from PIL import Image
from threading import Thread
from assets.package.screenshote.capture import ScreenShot
import pyautogui
import pyperclip
import keyboard
import time
import schedule
import json
import os
import webbrowser
import re


# Paths
__BASE_DIR__ = os.path.dirname(os.path.abspath(__file__))
__ASSETS_DIR__ = os.path.join(__BASE_DIR__, "assets")
__ACTIONS_DIR__ = os.path.join(os.getcwd(), "actions")

os.makedirs(__ACTIONS_DIR__, exist_ok=True)

# Images
__IMAGE_ICON__ = os.path.join(__ASSETS_DIR__, "img\\icon.png")

class FileJson:

    def __init__(self, name: str=None):
        self.__file_exist = False
        self.__file_path = os.path.join(__ASSETS_DIR__, f"{name}.json")
        self.__createFileJson(name)
    
    def __createFileJson(self, nm: str):
        if not os.path.exists(self.__file_path):
            self.__file_exist = True
            with open(self.__file_path, "x", encoding="utf-8") as fileJs:
                fileJs.close()
    
    def set(self, **kwargs):
        with open(self.__file_path, "w", encoding="utf-8") as fileJs:
            json.dump(kwargs, fileJs, indent=4, sort_keys=True)
            fileJs.close()

    def get(self):
        with open(self.__file_path, "r", encoding="utf-8") as fileJs:
            setting = json.load(fileJs,)
            fileJs.close()
        return setting

    def checkCreate(self):
        return self.__file_exist

class Actions:

    def __init__(self, master: object=None):
        self.__master = master
        self.__set_position = None
        self.__set_click = 1
        self.__text_content = ""
        self.__set_wait = 0
        self.__set_scroll = 0
        self.__set_url = ""
        self.__set_hotkey = ""
        self.__set_message = ""
        self.__set_locate = ""
    
    def resizeWindow(self, window: object, size: tuple[int, int] | list[int, int]):
        width = size[0]
        height = size[1]
        pos_x = (window.winfo_screenwidth() - width) / 2
        pos_y = (window.winfo_screenheight() - height) / 2
        window.geometry("%dx%d+%d+%d" % (width, height, pos_x, pos_y))

    def windowMoveTo(self):

        def set_position():
            x, y = ent_pos_x.get(), ent_pos_y.get()
            if x and y:
                self.__set_position = (int(x), int(y))
            else:
                self.__set_position = ()
            toplevel.destroy()

        toplevel = Toplevel(self.__master, padx=15, pady=15)
        toplevel.title("Move To")
        self.resizeWindow(toplevel, (300, 200))
        toplevel.columnconfigure((0, 1), weight=1)
        toplevel.rowconfigure(2, weight=1)

        lbl_pos_x = Label(toplevel, text="Position X :", font=(None, 10))
        lbl_pos_x.grid(row=0, column=0, padx=(0, 5), pady=(5, 0))
        ent_pos_x = ttk.Entry(toplevel, justify=CENTER)
        ent_pos_x.grid(row=0, column=1, sticky="we", pady=(5, 0))
        ent_pos_x.focus()

        lbl_pos_y = Label(toplevel, text="Position Y :", font=(None, 10))
        lbl_pos_y.grid(row=1, column=0, padx=(0, 5), pady=(5, 0))
        ent_pos_y = ttk.Entry(toplevel, justify=CENTER)
        ent_pos_y.grid(row=1, column=1, sticky="we", pady=(5, 0))

        btn_set = Button(toplevel, text="set argument", relief="groove", command=set_position)
        btn_set.grid(row=2, column=0, columnspan=2, pady=(5, 0), sticky="news")

        toplevel.grab_set()
        toplevel.wait_window()
        
        return self.__set_position
    
    def windowCLick(self):

        def set_clciks():
            c = ent_count_clicks.get()
            if c:
                self.__set_click = int(c)
            else:
                self.__set_click = None
            toplevel.destroy()

        toplevel = Toplevel(self.__master, padx=15, pady=15)
        self.resizeWindow(toplevel, (300, 200))
        toplevel.title("Click")
        toplevel.columnconfigure((0, 1), weight=1)
        toplevel.rowconfigure(1, weight=1)
        
        lbl_count_clicks = Label(toplevel, text="Clicks :", font=(None, 10))
        lbl_count_clicks.grid(row=0, column=0, padx=(0, 5), pady=(5, 0))
        ent_count_clicks = ttk.Entry(toplevel, justify=CENTER)
        ent_count_clicks.grid(row=0, column=1, sticky="we", pady=(5, 0))
        ent_count_clicks.focus()

        btn_set = Button(toplevel, text="set argument", relief="groove", command=set_clciks)
        btn_set.grid(row=1, column=0, columnspan=2, pady=(5, 0), sticky="news")

        toplevel.grab_set()
        toplevel.wait_window()
        
        return self.__set_click
    
    def windowText(self):
        self.__text_content = ""

        def set_text():
            self.__text_content = textbox.get("0.1", "end")
            toplevel.destroy()

        toplevel = Toplevel(self.__master, padx=15, pady=15)
        self.resizeWindow(toplevel, (400, 400))
        toplevel.title("Click")
        toplevel.columnconfigure((0, 1), weight=1)
        toplevel.rowconfigure(1, weight=1)
        
        lbl_text = Label(toplevel, text="Text :", font=(None, 10))
        lbl_text.pack(anchor="nw")
        textbox = ScrolledText(toplevel, padx=10, pady=10, width=25, height=10)
        textbox.pack(fill=X, pady=(5, 10))
        textbox.focus()

        btn_set = Button(toplevel, text="set argument", relief="groove", command=set_text)
        btn_set.pack(fill=BOTH, expand=1)

        toplevel.grab_set()
        toplevel.wait_window()
        return self.__text_content

    def windowWait(self):

        def set_wait():
            s = ent_time_sleep.get()
            if s:
                self.__set_wait = float(s)

            toplevel.destroy()

        toplevel = Toplevel(self.__master, padx=15, pady=15)
        toplevel.resizable(False, False)
        toplevel.wm_attributes("-toolwindow", True)
        toplevel.title("Wait")
        toplevel.columnconfigure((0, 1), weight=1)
        toplevel.rowconfigure(1, weight=1)
        self.resizeWindow(toplevel, (300, 200))
        lbl_time_sleep = Label(toplevel, text="Sleep :", font=(None, 10))
        lbl_time_sleep.grid(row=0, column=0, padx=(0, 5), pady=(5, 0))
        ent_time_sleep = ttk.Entry(toplevel, justify=CENTER)
        ent_time_sleep.grid(row=0, column=1, sticky="we", pady=(5, 0))
        ent_time_sleep.focus()
        btn_set = Button(toplevel, text="set argument", relief="groove", command=set_wait)
        btn_set.grid(row=1, column=0, columnspan=2, pady=(5, 0), sticky="news")
        toplevel.grab_set()
        toplevel.wait_window()
        return self.__set_wait
    
    def windowUrl(self):

        def set_url():
            get_url = ent_url.get()
            if get_url:
                self.__set_url = get_url

            toplevel.destroy()

        toplevel = Toplevel(self.__master, padx=15, pady=15)
        toplevel.resizable(False, False)
        toplevel.wm_attributes("-toolwindow", True)
        toplevel.title("Url")
        toplevel.columnconfigure((1), weight=1)
        toplevel.rowconfigure(1, weight=1)
        self.resizeWindow(toplevel, (400, 200))
        lbl_url = Label(toplevel, text="Url :", font=(None, 10))
        lbl_url.grid(row=0, column=0, padx=(0, 5), pady=(5, 0))
        ent_url = ttk.Entry(toplevel, justify=CENTER)
        ent_url.grid(row=0, column=1, sticky="we", pady=(5, 0))
        ent_url.focus()
        btn_set = Button(toplevel, text="set argument", relief="groove", command=set_url)
        btn_set.grid(row=1, column=0, columnspan=2, pady=(10, 0), sticky="news")
        toplevel.grab_set()
        toplevel.wait_window()
        return self.__set_url

    def windowHotKey(self):

        def set_hotkey():
            get_hotkey = ent_hotkey.get()
            if get_hotkey:
                self.__set_hotkey = get_hotkey

            toplevel.destroy()

        toplevel = Toplevel(self.__master, padx=15, pady=15)
        toplevel.resizable(False, False)
        toplevel.wm_attributes("-toolwindow", True)
        toplevel.title("Hotkey")
        toplevel.columnconfigure((1), weight=1)
        toplevel.rowconfigure(1, weight=1)
        self.resizeWindow(toplevel, (400, 200))
        lbl_hotkey = Label(toplevel, text="Hotkey :", font=(None, 10))
        lbl_hotkey.grid(row=0, column=0, padx=(0, 5), pady=(5, 0))
        ent_hotkey = ttk.Entry(toplevel, justify=CENTER)
        ent_hotkey.grid(row=0, column=1, sticky="we", pady=(5, 0))
        ent_hotkey.focus()
        btn_set = Button(toplevel, text="set argument", relief="groove", command=set_hotkey)
        btn_set.grid(row=1, column=0, columnspan=2, pady=(10, 0), sticky="news")
        toplevel.grab_set()
        toplevel.wait_window()
        return self.__set_hotkey

    def windowMessage(self):

        def set_message():
            get_message = ent_message.get()
            if get_message:
                self.__set_message = get_message

            toplevel.destroy()

        toplevel = Toplevel(self.__master, padx=15, pady=15)
        toplevel.resizable(False, False)
        toplevel.wm_attributes("-toolwindow", True)
        toplevel.title("Message")
        toplevel.columnconfigure((1), weight=1)
        toplevel.rowconfigure(1, weight=1)
        self.resizeWindow(toplevel, (400, 200))
        lbl_message = Label(toplevel, text="Content :", font=(None, 10))
        lbl_message.grid(row=0, column=0, padx=(0, 5), pady=(5, 0))
        ent_message = ttk.Entry(toplevel, justify=CENTER)
        ent_message.grid(row=0, column=1, sticky="we", pady=(5, 0))
        ent_message.focus()
        btn_set = Button(toplevel, text="set argument", relief="groove", command=set_message)
        btn_set.grid(row=1, column=0, columnspan=2, pady=(10, 0), sticky="news")
        toplevel.grab_set()
        toplevel.wait_window()
        return self.__set_message

    def windowScroll(self):

        def set_scroll():
            get_scroll = ent_scroll.get()
            if get_scroll:
                self.__set_scroll = get_scroll

            toplevel.destroy()

        toplevel = Toplevel(self.__master, padx=15, pady=15)
        toplevel.resizable(False, False)
        toplevel.wm_attributes("-toolwindow", True)
        toplevel.title("Scroll")
        toplevel.columnconfigure((1), weight=1)
        toplevel.rowconfigure(1, weight=1)
        self.resizeWindow(toplevel, (400, 200))
        lbl_scroll = Label(toplevel, text="Step :", font=(None, 10))
        lbl_scroll.grid(row=0, column=0, padx=(0, 5), pady=(5, 0))
        ent_scroll = ttk.Entry(toplevel, justify=CENTER)
        ent_scroll.grid(row=0, column=1, sticky="we", pady=(5, 0))
        ent_scroll.focus()
        btn_set = Button(toplevel, text="set argument", relief="groove", command=set_scroll)
        btn_set.grid(row=1, column=0, columnspan=2, pady=(10, 0), sticky="news")
        toplevel.grab_set()
        toplevel.wait_window()
        return self.__set_scroll
    
    def windowLocate(self):

        def set_locate():
            get_locate = ent_locate.get()
            if get_locate:
                self.__set_locate = get_locate
            toplevel.destroy()

        def event_select_file(event):
            file = filedialog.askopenfilename(title="Select Image", filetypes=[("PNG", "*.png"), ("JPG", "*.jpg")],
                                              parent=toplevel)
            if file:
                value_locate.set(file)
        
        def select_item():
            path_screenshot = os.path.join(__ASSETS_DIR__, "screenshot")

            os.makedirs(path_screenshot, exist_ok=True)

            sc = ScreenShot(path_screenshot, 1.0)
            if sc.getPositions():
                self.__set_locate = sc.getPath()
            toplevel.destroy()
        
        toplevel = Toplevel(self.__master, padx=15, pady=15)
        toplevel.resizable(False, False)
        toplevel.wm_attributes("-toolwindow", True)
        toplevel.title("Locate")
        toplevel.columnconfigure(1, weight=1)
        toplevel.rowconfigure(2, weight=1)
        self.resizeWindow(toplevel, (400, 200))
        lbl_locate = Label(toplevel, text="Image :", font=(None, 10))
        lbl_locate.grid(row=0, column=0, padx=(0, 5), pady=(5, 0))
        value_locate = StringVar()
        ent_locate = ttk.Entry(toplevel, justify=CENTER, textvariable=value_locate, state="readonly")
        ent_locate.grid(row=0, column=1, sticky="we", pady=(5, 0))
        ent_locate.focus()
        ent_locate.bind("<Button-1>", event_select_file)
        btn_screenshot = Button(toplevel, text="Select item from screen", relief="groove", command=select_item)
        btn_screenshot.grid(row=1, column=0, columnspan=2, pady=(10, 0), sticky="news")
        btn_set = Button(toplevel, text="set argument", relief="groove", command=set_locate)
        btn_set.grid(row=2, column=0, columnspan=2, pady=(10, 0), sticky="news")
        toplevel.grab_set()
        toplevel.wait_window()
        return self.__set_locate

class Application( Tk ):
    
    def __init__(self):
        Tk.__init__(self)
        # hide window
        # Run the system tray in a separate thread
        tray_thread = Thread(target=self.start_tray, daemon=True)
        tray_thread.start()
        self.resizeWindow(self, (600,700))
        self.title("ActionAutomator")
        self.protocol('WM_DELETE_WINDOW', self.hide_window)
        self.resizable(False, False)
        self.icon = PhotoImage(file=__IMAGE_ICON__)
        self.iconphoto(False, self.icon)
        # style
        self.style = ttk.Style(self)
        # container tabs
        self.style.layout("Tab",
        [('Notebook.tab', {'sticky': 'nswe', 'children':
            [('Notebook.padding', {'side': 'top', 'sticky': 'nswe', 'children':
                #[('Notebook.focus', {'side': 'top', 'sticky': 'nswe', 'children':
                    [('Notebook.label', {'side': 'top', 'sticky': ''})],
                #})],
            })],
        })]
        )
        self.style.configure("TNotebook.Tab", width=1000, anchor="n")
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=BOTH, expand=1)
        # tabs
        self.tab_main = Frame(self.notebook, padx=25, pady=25)
        self.tab_actions = Frame(self.notebook, padx=25, pady=25)
        self.tab_threads = Frame(self.notebook)
        self.tab_setting = Frame(self.notebook, padx=25, pady=25)
        # add tabs to container
        self.notebook.add(self.tab_main, text="Action Recorder")
        self.notebook.add(self.tab_actions, text="Actions")
        self.notebook.add(self.tab_threads, text="Threads")
        self.notebook.add(self.tab_setting, text="Settings")
        # variables
        self.list_moveto = {}
        self.list_dragto = {}
        self.list_clicks = {}
        self.list_texts = {}
        self.list_wait = {}
        self.list_urls = {}
        self.list_hotkeys = {}
        self.list_messages = {}
        self.list_scroll = {}
        self.list_locate = {}
        self.terminate_automation = False
        self.terminate_schedule = True
        # setting
        self.setting_json = FileJson("settings")
        if self.setting_json.checkCreate():
            self.setting_json.set(
                wait=1.0,
            )
        # file json
        self.data_json = {}
        # jobs
        self._jobs = {}
        # id event
        self._action_counter = 1
        # designs
        self.mainDesign()
        self.actionDesign()
        self.threadDesign()
        self.settingDesign()
        # update code
        self.updateCode()
        # auto display position
        self.autoDisplayCurrentPosition()
        # create button events
        self.__createButtonEvents()
        # load actions
        self.loadActions()
        # start schedule
        self.runSchedule()

    def resizeWindow(self, window: object, size: tuple[int, int] | list[int, int]):
        width = size[0]
        height = size[1]
        pos_x = (window.winfo_screenwidth() - width) / 2
        pos_y = (window.winfo_screenheight() - height) / 2
        window.geometry("%dx%d+%d+%d" % (width, height, pos_x, pos_y))

######################################################################################
################################### Designs ##########################################
######################################################################################

    def mainDesign(self):
        self.ma_lblframe_info = LabelFrame(self.tab_main, text="Info", pady=10, padx=10)
        self.ma_lblframe_info.pack(fill=X)
        self.ma_lblframe_info.columnconfigure((1,3), weight=1)

        self.ma_lbl_name = Label(self.ma_lblframe_info, text="Action Name :", font=(None, 10))
        self.ma_lbl_name.grid(row=0, column=0, padx=(0, 5))
        self.ma_value_name = StringVar(value="Action 1")
        self.ma_ent_name = ttk.Entry(self.ma_lblframe_info, textvariable=self.ma_value_name)
        self.ma_ent_name.grid(row=0, column=1, sticky="we", columnspan=4)

        # get current positions
        current_position = pyautogui.position()

        self.ma_lbl_pos_x = Label(self.ma_lblframe_info, text="Position X :", font=(None, 10))
        self.ma_lbl_pos_x.grid(row=1, column=0, padx=(0, 5), pady=(5, 0))
        self.ma_value_pos_x = IntVar(value=current_position[0])
        self.ma_ent_pos_x = ttk.Entry(self.ma_lblframe_info, textvariable=self.ma_value_pos_x, justify=CENTER, state="readonly")
        self.ma_ent_pos_x.grid(row=1, column=1, sticky="we", padx=(0, 10), pady=(5, 0))

        self.ma_lbl_pos_y = Label(self.ma_lblframe_info, text="Position Y :", font=(None, 10))
        self.ma_lbl_pos_y.grid(row=1, column=2, padx=(0, 5), pady=(5, 0))
        self.ma_value_pos_y = IntVar(value=current_position[1])
        self.ma_ent_pos_y = ttk.Entry(self.ma_lblframe_info, textvariable=self.ma_value_pos_y, justify=CENTER, state="readonly")
        self.ma_ent_pos_y.grid(row=1, column=3, sticky="we", pady=(5, 0))

        self.style.configure("TButton", font=(None, 15))

        ################################# Schedules
        self.ma_lblframe_schedule = LabelFrame(self.tab_main, text="Schedule", pady=10, padx=10)
        self.ma_lblframe_schedule.pack(fill=X)
        self.ma_lblframe_schedule.columnconfigure((1,3,5, 7), weight=1)
        # Days
        self.ma_lbl_days = Label(self.ma_lblframe_schedule, text="Days :", font=(None, 10))
        self.ma_lbl_days.grid(row=0, column=0, padx=(0, 5))
        self.ma_value_day = StringVar()
        self.ma_cbx_values = ["everyday", "sturday", "sunday", "monday", "tuseday", "wednesday", "thursday", "friday"]
        self.ma_cbx_days = ttk.Combobox(self.ma_lblframe_schedule, justify=CENTER, stat="disabled", values=self.ma_cbx_values,
        textvariable=self.ma_value_day)
        self.ma_cbx_days.grid(row=0, column=1, sticky="we", padx=(0, 10))
        self.ma_cbx_days.current(0)
        # Hour
        self.ma_lbl_hour = Label(self.ma_lblframe_schedule, text="Hour :", font=(None, 10))
        self.ma_lbl_hour.grid(row=0, column=2, padx=(0, 5))
        self.ma_value_hour = IntVar(value=0)
        self.ma_spx_hour = ttk.Spinbox(self.ma_lblframe_schedule, textvariable=self.ma_value_hour, justify=CENTER, 
                                        from_=0, to=24, state="disabled")
        self.ma_spx_hour.grid(row=0, column=3, sticky="we", padx=(0, 10))
        # Minutes
        self.ma_lbl_minutes = Label(self.ma_lblframe_schedule, text="Minutes :", font=(None, 10))
        self.ma_lbl_minutes.grid(row=0, column=4, padx=(0, 5))
        self.ma_value_minutes = IntVar(value=0)
        self.ma_spx_minutes = ttk.Spinbox(self.ma_lblframe_schedule, textvariable=self.ma_value_minutes, justify=CENTER, 
                                        from_=0, to=59, state="disabled")
        self.ma_spx_minutes.grid(row=0, column=5, sticky="we")
        # active schdeule
        self.ma_value_schedule_active = BooleanVar()
        self.ma_cb_schedule_active = Checkbutton(self.ma_lblframe_schedule, onvalue=True, offvalue=False, 
                                                 variable=self.ma_value_schedule_active, command=self.eventScheduleActive)
        self.ma_cb_schedule_active.grid(row=0, column=6, padx=(10, 0))

        ################################# events
        self.ma_frame_content = Frame(self.tab_main)
        self.ma_frame_content.pack(fill=BOTH, expand=1)

        self.ma_lblframe_events = LabelFrame(self.ma_frame_content, text="Events")
        self.ma_lblframe_events.pack(side=LEFT, fill=Y)
        
        self.ma_canvas_events = Canvas(self.ma_lblframe_events, bd=0, highlightthickness=0, width=150)
        self.ma_canvas_events.pack(fill=BOTH, expand=1, side=LEFT)
        self.ma_scroll_events = Scrollbar(self.ma_lblframe_events, command=self.ma_canvas_events.yview)
        self.ma_scroll_events.pack(fill=Y, side=LEFT)
        self.ma_canvas_events.configure(yscrollcommand=self.ma_scroll_events.set)
        self.ma_frame_events = Frame(self.ma_canvas_events)
        self.ma_frame_events_id = self.ma_canvas_events.create_window(0, 0, window=self.ma_frame_events, anchor=NW)
        self.ma_canvas_events.bind("<Configure>", lambda e: self.ma_canvas_events.itemconfigure(self.ma_frame_events_id, width=e.width))
        self.ma_frame_events.bind("<Configure>", lambda e: self.ma_canvas_events.configure(scrollregion=self.ma_canvas_events.bbox("all")))

        ################################# attributes
        self.ma_frame_attributes = Frame(self.ma_frame_content)
        self.ma_frame_attributes.pack(fill=BOTH, expand=1, side=LEFT, pady=(10, 0), padx=(10, 0))

        self.ma_frame_table = Frame(self.ma_frame_attributes)
        self.ma_frame_table.pack(fill=BOTH, expand=1)

        self.column_width = (359 // 3) + 20

        self.ma_treeview = ttk.Treeview(self.ma_frame_table, columns=('1', '2', '3'), show="headings")
        self.ma_treeview.column('1', anchor=CENTER, width=60, stretch=False)
        self.ma_treeview.column('2', anchor=CENTER, width=self.column_width, stretch=False)
        self.ma_treeview.column('3', anchor=CENTER, width=self.column_width, stretch=False)
        self.ma_treeview.heading('1', anchor=CENTER, text="ID")
        self.ma_treeview.heading('2', anchor=CENTER, text="Event")
        self.ma_treeview.heading('3', anchor=CENTER, text="Argument")
        self.ma_treeview.pack(fill=BOTH, expand=1, side=LEFT, anchor=NW)
        self.ma_treeview.bind("<Double-1>", self.__editOnAction)
        self.ma_treeview.bind("<Delete>", self.deleteActionFromTable)
        self.ma_treeview.bind("<Control-d>", self.duplicateAction)

        self.tab_main.bind("<Button-1>", lambda e: self.unselection(e, self.ma_treeview))
        self.ma_lblframe_info.bind("<Button-1>", lambda e: self.unselection(e, self.ma_treeview))
        self.ma_lblframe_events.bind("<Button-1>", lambda e: self.unselection(e, self.ma_treeview))
        self.ma_lbl_name.bind("<Button-1>", lambda e: self.unselection(e, self.ma_treeview))
        self.ma_lbl_pos_x.bind("<Button-1>", lambda e: self.unselection(e, self.ma_treeview))
        self.ma_lbl_pos_y.bind("<Button-1>", lambda e: self.unselection(e, self.ma_treeview))
        self.ma_ent_name.bind("<Button-1>", lambda e: self.unselection(e, self.ma_treeview))
        self.ma_ent_pos_x.bind("<Button-1>", lambda e: self.unselection(e, self.ma_treeview))
        self.ma_ent_pos_y.bind("<Button-1>", lambda e: self.unselection(e, self.ma_treeview))

        self.ma_scroll_table = Scrollbar(self.ma_frame_table, command=self.ma_treeview.yview)
        self.ma_scroll_table.pack(fill=Y, side=LEFT)

        self.ma_treeview.configure(yscrollcommand=self.ma_scroll_table.set)

        self.ma_btn_run_action = Button(self.ma_frame_attributes, text="Run", font=(None, 10), relief=GROOVE, command=self.startAutomation)
        self.ma_btn_run_action.pack(fill=X, pady=(5, 0))

        self.ma_btn_loop_action = Button(self.ma_frame_attributes, text="Loop", font=(None, 10), relief=GROOVE,
        command=lambda: self.startAutomation(True))
        self.ma_btn_loop_action.pack(fill=X, pady=(5, 0))

        self.ma_btn_clear_action = Button(self.ma_frame_attributes, text="Clear", font=(None, 10), relief=GROOVE, command=self.resetTabAction)
        self.ma_btn_clear_action.pack(fill=X, pady=5)

        self.ma_btn_save_action = Button(self.ma_frame_attributes, text="Save Action", font=(None, 10), relief=GROOVE,
                                         command=self.saveAction)
        self.ma_btn_save_action.pack(fill=X)

    def actionDesign(self):
        # content search
        self.ac_lblframe_search = LabelFrame(self.tab_actions, text="Search", pady=10, padx=10)
        self.ac_lblframe_search.pack(fill=X)
        # input search name
        self.ac_lbl_sr_name = Label(self.ac_lblframe_search, text="Action Name :", font=(None, 10))
        self.ac_lbl_sr_name.pack(side=LEFT)
        self.ac_value_sr_name = StringVar()
        self.ac_ent_sr_name = ttk.Entry(self.ac_lblframe_search, textvariable=self.ac_value_sr_name)
        self.ac_ent_sr_name.pack(side=LEFT, fill=X, expand=1)
        self.ac_ent_sr_name.bind_all("<Key>", self.searchOnAction)
        # content table actions
        self.ac_frame_table = Frame(self.tab_actions)
        self.ac_frame_table.pack(fill=BOTH, expand=1, pady=10)
        # table actions
        self.ac_treeview = ttk.Treeview(self.ac_frame_table, columns=('1'), show="headings")
        self.ac_treeview.column('1', anchor=CENTER)
        self.ac_treeview.heading('1', anchor=CENTER, text="Actions".center(50, "*"))
        self.ac_treeview.pack(fill=BOTH, expand=1, side=LEFT, anchor=NW)
        # scrollbar
        self.ac_scroll_table = Scrollbar(self.ac_frame_table, command=self.ac_treeview.yview)
        self.ac_scroll_table.pack(fill=Y, side=LEFT)
        # set scrollbar in table
        self.ac_treeview.configure(yscrollcommand=self.ac_scroll_table.set)

        # button return action
        self.ac_btn_ret_action = Button(self.tab_actions, text="Return Action", font=(None, 10), relief=GROOVE, pady=10,
        command=self.returnAction)
        self.ac_btn_ret_action.pack(fill=X, pady=(0, 5))

        # button delete action
        self.ac_btn_del_action = Button(self.tab_actions, text="Delete Action", font=(None, 10), relief=GROOVE, pady=10, command=self.deleteAction)
        self.ac_btn_del_action.pack(fill=X, pady=(0, 5))

    def threadDesign(self):
        column_width = (596 // 5) - 5
        # table thread
        self.th_treeview = ttk.Treeview(self.tab_threads, columns=('1', '2', '3', '4', '5'), show="headings")
        self.th_treeview.column('1', anchor=CENTER, stretch=False, width=column_width)
        self.th_treeview.column('2', anchor=CENTER, stretch=False, width=column_width)
        self.th_treeview.column('3', anchor=CENTER, stretch=False, width=column_width)
        self.th_treeview.column('4', anchor=CENTER, stretch=False, width=column_width)
        self.th_treeview.column('5', anchor=CENTER, stretch=False, width=column_width)
        self.th_treeview.heading('1', anchor=CENTER, text="#")
        self.th_treeview.heading('2', anchor=CENTER, text="Action")
        self.th_treeview.heading('3', anchor=CENTER, text="Day")
        self.th_treeview.heading('4', anchor=CENTER, text="Time")
        self.th_treeview.heading('5', anchor=CENTER, text="State")
        self.th_treeview.pack(fill=BOTH, expand=True, side=LEFT)
        self.th_treeview.bind("<Button-1>", self.modeAction)

        # scrollbar
        self.th_scroll_table = ttk.Scrollbar(self.tab_threads, command=self.ac_treeview.yview)
        self.th_scroll_table.pack(fill=Y, side=LEFT)
        # set scrollbar in table
        self.th_treeview.configure(yscrollcommand=self.th_scroll_table.set)

    def settingDesign(self):
        self.frm_setting = Frame(self.tab_setting)
        self.frm_setting.pack(fill=X)
        # general
        self.lbl_wait = Label(self.frm_setting, text="Wait")
        self.lbl_wait.pack(anchor="nw")
        self.value_wait = DoubleVar(value=1.0)
        self.sp_wait = ttk.Spinbox(self.frm_setting, textvariable=self.value_wait, justify="center", from_=1.0, 
        to=2.5, state="readonly", increment=0.1)
        self.sp_wait.pack(anchor="nw")
        self.btn_save = Button(self.tab_setting, text="Save", relief=GROOVE, command=self.updateSetting)
        self.btn_save.pack(fill=X, pady=(10, 0), side=BOTTOM)

######################################################################################
###################### Programming [ Page Main] ######################################
######################################################################################

    def __createButtonEvents(self):
        def on_scroll(event):
            if event.delta > 0:
                self.ma_canvas_events.yview_scroll(-1, "units")
            else:
                self.ma_canvas_events.yview_scroll(1, "units")

        events = [
            ("move_to", self.__eventMoveTo), ("leftClick", self.__eventLeftClick), ("middleClick", self.__eventMiddleClick), 
            ("rightClick", self.__eventRightClick), ("doubleClick", self.__eventDoubleClick), ("tripleClick", self.__eventTripleClick),
            ("drag_to", self.__eventDragTo), ("write", self.__eventWrite),
            ("wait", self.__eventWait), ("url", self.__eventUrl), ("hotkey", self.__eventHotkey), 
            ("message", self.__eventMessage), ("scroll", self.__eventScroll), ("locate", self.__eventLocate)
        ]
        
        for event in events:
            btn = Button(self.ma_frame_events, text=event[0], pady=10, command=event[1])
            btn.pack(fill=X)
            btn.bind("<MouseWheel>", on_scroll)
            btn.bind("<Button-1>", lambda e: self.unselection(e, self.ma_treeview))

    def unselection(self, e, treeview):
        for item in treeview.selection():
            treeview.selection_remove(item)
    
    def lockButton(self, lock: bool=True):
        if lock:
            self.ma_btn_run_action["state"] = "disabled"
            self.ma_btn_loop_action["state"] = "disabled"
            self.ma_btn_clear_action["state"] = "disabled"
            self.ma_btn_save_action["state"] = "disabled"
        else:
            self.ma_btn_run_action["state"] = "normal"
            self.ma_btn_loop_action["state"] = "normal"
            self.ma_btn_clear_action["state"] = "normal"
            self.ma_btn_save_action["state"] = "normal"

    def autoDisplayCurrentPosition(self):
        current_position = pyautogui.position()
        self.ma_value_pos_x.set(current_position[0])
        self.ma_value_pos_y.set(current_position[1])
        self.after(10, self.autoDisplayCurrentPosition)

    def clearMainTable(self):
        for item in self.ma_treeview.get_children():
            self.ma_treeview.delete(item)

    def resetTabAction(self):
        msg_ask = messagebox.askyesno("Reset", "do you want to reset action ?", icon="warning", default="no")
        if msg_ask:
            self.clearMainTable()
            self.clearActionDictionaries()
            self.ma_value_name.set("")
            self._action_counter = 1
            self.title("ActionAutomator")

    def eventScheduleActive(self):
        state = "readonly" if self.ma_value_schedule_active.get() else "disabled"
        self.ma_cbx_days["state"] = state
        self.ma_spx_hour["state"] = state
        self.ma_spx_minutes["state"] = state

######################################################################################
###################### Programming [ Page Actions] ###################################
######################################################################################

    def clearActionDictionaries(self):
        self.list_clicks.clear()
        self.list_moveto.clear()
        self.list_texts.clear()
        self.list_dragto.clear()
        self.list_wait.clear()
        self.list_urls.clear()

    def updateActions(self, data_json: dict):
        self.list_clicks.update(data_json["clicks"])
        self.list_moveto.update(data_json["moveto"])
        self.list_texts.update(data_json["texts"])
        self.list_dragto.update(data_json["dragto"])
        self.list_wait.update(data_json["waits"])
        self.list_locate.update(data_json["locates"])
        self.list_messages.update(data_json["messages"])
        self.list_urls.update(data_json["urls"])
        self.list_hotkeys.update(data_json["hotkeys"])
        self.list_scroll.update(data_json["scrolls"])

    def loadActions(self, *actions):
        # get actions
        actions = os.listdir(__ACTIONS_DIR__) if not self.ac_ent_sr_name.get() else actions
        # clear table
        for item in self.ac_treeview.get_children():
            self.ac_treeview.delete(item)
        for item in self.th_treeview.get_children():
            self.th_treeview.delete(item)
        # insert action name in table
        for inedx, action in enumerate(actions, 1):
            if action.endswith(".json"):
                action_name = action.rstrip(".json")
                # insert in action treeview
                self.ac_treeview.insert('', "end", values=(action_name,))
                # insert in thread treeview
                fileJson = open(os.path.join(__ACTIONS_DIR__, action), 'r', encoding="utf-8")
                data_json = json.load(fileJson)["schedule"]
                fileJson.close()
                self.th_treeview.insert('', "end", values=(inedx, action_name, data_json["day"], data_json["time"], "running" if data_json["active"] else "stop",))

    def returnAction(self, name: str=None, data_json: dict=None):
        item = self.ac_treeview.selection()
        if item or name:
            values = self.ac_treeview.item(item[0])["values"] if not name else [name]
            if not data_json:
                path_file = os.path.join(__ACTIONS_DIR__, f"{values[0]}.json")
                fileJson = open(path_file, 'r', encoding="utf-8")
                data_json = json.load(fileJson)
                fileJson.close()
            # set name in field "action name"
            self.ma_value_name.set(values[0])
            # clear all action [ dictionary ]
            self.clearActionDictionaries()
            # ترتيب القاموس بناءً على الأرقام الموجودة داخل المفاتيح
            self.updateActions(data_json["actions"])
            # clear main table
            self.clearMainTable()
            # handel data 
            action_map = {
                "moveto": lambda k, v: ("Move To", f"x={v['x']} | y={v['y']}"),
                "dragto": lambda k, v: ("Drag To", f"x={v['x']} | y={v['y']}"),
                "clicks": lambda k, v: (f"{v['type'].capitalize()} Click", 
                                        f"clicks={v['clicks']}" if v["type"] not in ["double", "triple"] else '-' ),
                "texts": lambda k, v: ("Write", f"{'full' if v['text'] else 'empty'}"),
                "waits": lambda k, v: ("Wait", f"{v['sleep']}s"),
                "urls": lambda k, v: ("Url", f"{v['url']}"),
                "locates": lambda k, v: ("Locate", f"{v['path']}"),
                "messages": lambda k, v: ("Message", f"{'full' if v['content'] else 'empty'}"),
                "hotkeys": lambda k, v: ("Hotkey", f"{v['key']}"),
                "scrolls": lambda k, v: ("Scroll", f"step={v['step'] if v['step'] else 'step=0'}"),
                
            }
            # insert data action in main table
            for action, values in data_json["actions"].items():
                if action in action_map:
                    for sub_key, sub_values in values.items():
                        action_type, argument = action_map[action](sub_key, sub_values)
                        self.ma_treeview.insert('', "end", values=(sub_key, action_type, argument))

            # sort action in table
            self.sort_treeview_by_column(self.ma_treeview, 0)
            # set schedule
            active = data_json["schedule"]["active"]
            hour, minutes = data_json["schedule"]["time"].split(":")
            self.ma_value_schedule_active.set(active)
            self.ma_value_hour.set(int(hour))
            self.ma_value_minutes.set(int(minutes))
            self.eventScheduleActive()
            # back to tab main
            self.notebook.select(0)
    
    def deleteAction(self):
        item = self.ac_treeview.selection()
        if item:
            name_action = self.ac_treeview.item(item[0])["values"][0]
            msg_ask = messagebox.askyesno("Delete Action", f"do you want to delete \"{name_action}\"", default="no", icon="warning")
            if msg_ask:
                file_path = os.path.join(__ACTIONS_DIR__, f"{name_action}.json")
                os.remove(file_path)
                self.loadActions()
        else:
            messagebox.showinfo("Delete Action", "please, select action")

    def sort_treeview_by_column(self, treeview, col_index):
        # استخراج جميع البيانات من الـ Treeview
        rows = [(treeview.item(child)["values"], child) for child in treeview.get_children('')]

        # فرز البيانات بناءً على العمود المطلوب
        sorted_rows = sorted(rows, key=lambda x: int(x[0][col_index]))

        # إعادة إدراج الصفوف بالترتيب الجديد
        for index, (values, child) in enumerate(sorted_rows):
            # last action id
            self._action_counter = index + 2
            # move row
            treeview.move(child, '', index)
        
    def searchOnAction(self, event):
        name = self.ac_value_sr_name.get()
        actions = [action for action in os.listdir(__ACTIONS_DIR__) if name in action.rstrip(".json")]
        self.loadActions(*actions)

    def duplicateAction(self, event):
        item = self.ma_treeview.selection()
        if item:
            values = self.ma_treeview.item(item[0])["values"]
            action_id = str(values[0])
            for d in [self.list_clicks, self.list_dragto, self.list_moveto, self.list_texts, 
                      self.list_urls, self.list_wait, self.list_hotkeys, self.list_scroll, 
                      self.list_messages, self.list_locate]:
                if action_id in d:
                    values[0] = self._action_counter
                    d[str(self._action_counter)] = d[str(action_id)]
                    break
            self.ma_treeview.insert('', "end", values=values)
            self._action_counter += 1
            self.ma_treeview.yview_moveto(1)

######################################################################################
###################### Programming [ Page Threads] ###################################
######################################################################################

    def modeAction(self, event):
        item = self.th_treeview.selection()
        if item:
            item = item[0]
            values = self.th_treeview.item(item)["values"]
            mode = False

            if values[-1] == "running":
                mode = False
                values[-1] = "stop"
                self.th_treeview.item(item, values=values)
                if values[1] in self._jobs:
                    schedule.cancel_job(self._jobs[values[1]])
                    if values[1] == self.ma_value_name.get():
                        self.ma_value_schedule_active.set(False)
                        self.eventScheduleActive()
            else:
                mode = True
                values[-1] = "running"
                self.th_treeview.item(item, values=values)
                if values[1] == self.ma_value_name.get():
                    self.ma_value_schedule_active.set(True)
                    self.eventScheduleActive()

            with open(os.path.join(__ACTIONS_DIR__, f"{values[1]}.json"), "r", encoding="utf-8") as fileJsonRead:
                data_json = json.load(fileJsonRead)
                data_json["schedule"]["active"] = mode
                with open(os.path.join(__ACTIONS_DIR__, f"{values[1]}.json"), "w", encoding="utf-8") as fileJsonWrite:
                    json.dump(data_json, fileJsonWrite, indent=4, sort_keys=True)

######################################################################################
###################### Programming [ Page Settings] ##################################
######################################################################################

    def updateCode(self):
        setting = self.setting_json.get()
        # setup
        pyautogui.PAUSE = setting["wait"]
        # set
        self.value_wait.set(setting["wait"])

    def updateSetting(self):
        # variables
        wait = self.value_wait.get()
        # update code
        pyautogui.PAUSE = wait
        # update file
        self.setting_json.set(wait=wait)
        # message
        messagebox.showinfo("setting", "updated !")

#########################################################################
####################### Events ##########################################
#########################################################################

    def __eventMoveTo(self):
        self.list_moveto[str(self._action_counter)] = {'x': 0, 'y': 0}            
        self.ma_treeview.insert('', END, values=(self._action_counter, "Move To", "x=0 | y=0"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")
    
    def __eventLeftClick(self):
        self.list_clicks[str(self._action_counter)] = {'clicks': 1, "type": "left"}            
        self.ma_treeview.insert('', END, values=(self._action_counter, "Left Click", "clicks=1"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")

    def __eventMiddleClick(self):
        self.list_clicks[str(self._action_counter)] = {'clicks': 1, "type": "middle"}            
        self.ma_treeview.insert('', END, values=(self._action_counter, "Middle Click", "clicks=1"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")

    def __eventRightClick(self):
        self.list_clicks[str(self._action_counter)] = {'clicks': 1, "type": "right"}            
        self.ma_treeview.insert('', END, values=(self._action_counter, "Right Click", "clicks=1"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")

    def __eventDoubleClick(self):
        self.list_clicks[str(self._action_counter)] = {"clicks": '-', "type": "double"}
        self.ma_treeview.insert('', END, values=(self._action_counter, "Double Click", "-"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")

    def __eventTripleClick(self):
        self.list_clicks[str(self._action_counter)] = {"clicks": '-', "type": "triple"}
        self.ma_treeview.insert('', END, values=(self._action_counter, "Triple Click", "-"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")
    
    def __eventDragTo(self):
        self.list_dragto[str(self._action_counter)] = {'x': 0, 'y': 0}
        self.ma_treeview.insert('', END, values=(self._action_counter, "Drag To", "x=0 | y=0"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")
    
    def __eventWrite(self):
        self.list_texts[str(self._action_counter)] = {"text": ""}
        self.ma_treeview.insert('', END, values=(self._action_counter, "Write", "empty"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")

    def __eventWait(self):
        self.list_wait[str(self._action_counter)] = {"sleep": 0}
        self.ma_treeview.insert('', END, values=(self._action_counter, "Wait", "0s"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")

    def __eventUrl(self):
        self.list_urls[str(self._action_counter)] = {"url": ''}
        self.ma_treeview.insert('', END, values=(self._action_counter, "Url", ""))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")

    def __eventHotkey(self):
        self.list_hotkeys[str(self._action_counter)] = {"key": ''}
        self.ma_treeview.insert('', END, values=(self._action_counter, "Hotkey", ""))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")

    def __eventMessage(self):
        self.list_messages[str(self._action_counter)] = {"content": ''}
        self.ma_treeview.insert('', END, values=(self._action_counter, "Message", "empty"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")

    def __eventScroll(self):
        self.list_scroll[str(self._action_counter)] = {"step": ''}
        self.ma_treeview.insert('', END, values=(self._action_counter, "Scroll", "step=0"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")

    def __eventLocate(self):
        self.list_locate[str(self._action_counter)] = {"path": ''}
        self.ma_treeview.insert('', END, values=(self._action_counter, "Locate", "empty"))
        self.ma_treeview.yview_moveto(1)
        self._action_counter += 1
        self.title("ActionAutomator*")
    
#########################################################################
####################### Schedule ########################################
#########################################################################

    def __runAutomationSchedule(self, name, automation):
        self.returnAction(name, automation)
        self.startAutomation()
    
    def create_jop(self, action_name: str, automation: dict):
        if automation["schedule"]["active"]:
            print("[schedule] ->", action_name)
            type_day = automation["schedule"]["day"]
            tm = automation["schedule"]["time"]
            match type_day:
                case "everyday":
                    job = schedule.every().day.at(tm).do(lambda nm=action_name, am=automation: self.__runAutomationSchedule(nm, am))
                    self._jobs[action_name] = job
                case "saturday":
                    job = schedule.every().saturday.at(tm).do(lambda nm=action_name, am=automation: self.__runAutomationSchedule(nm, am))
                    self._jobs[action_name] = job
                case "sunday":
                    job = schedule.every().sunday.at(tm).do(lambda nm=action_name, am=automation: self.__runAutomationSchedule(nm, am))
                    self._jobs[action_name] = job
                case "monday":
                    job = schedule.every().monday.at(tm).do(lambda nm=action_name, am=automation: self.__runAutomationSchedule(nm, am))
                    self._jobs[action_name] = job
                case "tuseday":
                    job = schedule.every().tuesday.at(tm).do(lambda nm=action_name, am=automation: self.__runAutomationSchedule(nm, am))
                    self._jobs[action_name] = job
                case "wednesday":
                    job = schedule.every().wednesday.at(tm).do(lambda nm=action_name, am=automation: self.__runAutomationSchedule(nm, am))
                    self._jobs[action_name] = job
                case "thursday":
                    job = schedule.every().thursday.at(tm).do(lambda nm=action_name, am=automation: self.__runAutomationSchedule(nm, am))
                    self._jobs[action_name] = job
                case "friday":
                    job = schedule.every().friday.at(tm).do(lambda nm=action_name, am=automation: self.__runAutomationSchedule(nm, am))
                    self._jobs[action_name] = job

    def runSchedule(self):

        def schedule_start():
            while self.terminate_schedule:
                schedule.run_pending()
                time.sleep(1)

        files = [(file, os.path.join(__ACTIONS_DIR__, file)) for file in os.listdir(__ACTIONS_DIR__)]
        all_actions = {}
        for file in files:
            action_name = file[0].rstrip(".json")
            with open(file[1], "r", encoding="utf-8") as fileJson:
                get_action_from_file = json.load(fileJson)
                all_actions[action_name] = get_action_from_file
                self.create_jop(action_name, get_action_from_file)
        
        thread_schedule = Thread(target=schedule_start,)
        thread_schedule.start()
     
#########################################################################
####################### Save Action #####################################
#########################################################################

    def saveAction(self):
        os.makedirs(__ACTIONS_DIR__, exist_ok=True)
        items = self.ma_treeview.get_children()
        value_name = self.ma_value_name.get()
        value_day = self.ma_value_day.get()
        value_hour = self.ma_value_hour.get()
        value_minutes = self.ma_value_minutes.get()
        value_schedule_active = self.ma_value_schedule_active.get()

        if value_name.strip() == '':
            messagebox.showinfo("Save Action","field \"Action Name\" empty.", icon="info")
            self.ma_ent_name.focus()
            return
              
        if value_schedule_active:
            if not value_hour and not value_minutes:
                messagebox.showerror("Save Action", "please, set time", icon="error")
                return

        if not items:
            messagebox.showerror("Save Action", "actions not found", icon="error")
            return

        if os.path.exists(os.path.join(__ACTIONS_DIR__, f"{value_name}.json")):
            ask_user = messagebox.askyesno("Save Action", "do you want to update action.", icon="info", default="no")
            if not ask_user:
                return
        
        data_json = {
            "actions": {
                "moveto": self.list_moveto,
                "dragto": self.list_dragto,
                "clicks": self.list_clicks,
                "texts" : self.list_texts,
                "waits" : self.list_wait,
                "urls"  : self.list_urls,
                "locates"  : self.list_locate,
                "messages"  : self.list_messages,
                "hotkeys"  : self.list_hotkeys,
                "scrolls"  : self.list_scroll,
            },
            "schedule": {"day": value_day, "time": f"{value_hour:02d}:{value_minutes:02d}", "active": value_schedule_active}
        }

        with open(os.path.join(__ACTIONS_DIR__, f"{value_name}.json"), "w", encoding="utf-8") as fileJson:
            json.dump(data_json, fileJson, indent=4, sort_keys=True)
        
        # schedule
        if value_schedule_active:
            self.create_jop(value_name, data_json)
        else:
            if value_name in self._jobs:
                schedule.cancel_job(self._jobs[value_name])
                print("[canceled] ->", value_name)

        # insert name to table actions
        self.loadActions()

        self.title("ActionAutomator")

        messagebox.showinfo("Save Action", "done", icon="info")

#########################################################################
####################### Automation ######################################
#########################################################################

    def checkButtonStopped(self):
        if keyboard.is_pressed("ctrl + shift + q"):
            self.ma_btn_run_action.configure(text="Stopping", bg="red")
            self.terminate_automation = True
            return
        self.after(1000, self.checkButtonStopped)

    def __editOnAction(self, event):
        item = self.ma_treeview.selection()
        if item:
            values = self.ma_treeview.item(item[0])["values"]
            action_id, action_name = str(values[0]), values[1]
            match action_name:
                case "Move To":
                    actions = Actions(self)
                    result = actions.windowMoveTo()
                    if result:
                        values[2] = f"x={result[0]} | y={result[1]}"
                        self.ma_treeview.item(item[0], values=values)
                        self.list_moveto[action_id] = {'x': result[0], 'y': result[1]}
                        self.title("ActionAutomator*")

                case "Drag To":
                    actions = Actions(self)
                    result = actions.windowMoveTo()
                    if result:
                        values[2] = f"x={result[0]} | y={result[1]}"
                        self.ma_treeview.item(item[0], values=values)
                        self.list_dragto[action_id].update({'x': result[0], 'y': result[1]})
                        self.title("ActionAutomator*")

                case "Left Click" | "Middle Click" | "Right Click":
                    actions = Actions(self)
                    result = actions.windowCLick()
                    if result:
                        values[2] = f"clicks={result}"
                        self.ma_treeview.item(item[0], values=values)
                        self.list_clicks[action_id].update({"clicks": result})
                        self.title("ActionAutomator*")
                
                case "Write":
                    actions = Actions(self)
                    result = actions.windowText()
                    if result.strip() != '':
                        values[2] = "full"
                        self.ma_treeview.item(item[0], values=values)
                        self.list_texts[action_id] = {"text": result}
                    else:
                        values[2] = "empty"
                        self.ma_treeview.item(item[0], values=values)
                        self.list_texts[action_id] = {"text": result}
                    self.title("ActionAutomator*")
                
                case "Wait":
                    actions = Actions(self)
                    result = actions.windowWait()
                    if result:
                        values[2] = f"{result}s"
                        self.ma_treeview.item(item[0], values=values)
                        self.list_wait[action_id].update({"sleep": result})
                        self.title("ActionAutomator*")

                case "Url":
                    actions = Actions(self)
                    result = actions.windowUrl()
                    if result:
                        values[2] = result
                        self.ma_treeview.item(item[0], values=values)
                        self.list_urls[action_id].update({"url": result})
                        self.title("ActionAutomator*")

                case "Hotkey":
                    actions = Actions(self)
                    result = actions.windowHotKey()
                    if result:
                        values[2] = result
                        self.ma_treeview.item(item[0], values=values)
                        self.list_hotkeys[action_id].update({"key": result})
                        self.title("ActionAutomator*")

                case "Message":
                    actions = Actions(self)
                    result = actions.windowMessage()
                    if result.strip() != '':
                        values[2] = "full"
                        self.ma_treeview.item(item[0], values=values)
                        self.list_messages[action_id] = {"content": result}
                    else:
                        values[2] = "empty"
                        self.ma_treeview.item(item[0], values=values)
                        self.list_messages[action_id] = {"content": result}
                    self.title("ActionAutomator*")
                
                case "Scroll":
                    actions = Actions(self)
                    result = actions.windowScroll()
                    if result:
                        values[2] = f"step={result}"
                        self.ma_treeview.item(item[0], values=values)
                        self.list_scroll[action_id].update({"step": result})
                        self.title("ActionAutomator*")

                case "Locate":
                    actions = Actions(self)
                    result = actions.windowLocate()
                    if result:
                        values[2] = result
                        self.ma_treeview.item(item[0], values=values)
                        self.list_locate[action_id].update({"path": result})
                        self.title("ActionAutomator*")

    def __automation(self):
        # change button text to "ctrl + q"
        self.ma_btn_run_action.configure(text="Ctrl + Shift + Q")
        # get all steps automation
        actions = self.ma_treeview.get_children()
        # loop on steps
        for action in actions:
            # terminate automation
            if self.terminate_automation:
                self.is_loop_on_actions = False
                break
            # select step from tables
            self.ma_treeview.selection_add(action)
            # get values from row tables
            item = self.ma_treeview.item(action)["values"]
            # get id step
            action_id = str(item[0])
            # get name step
            action_name = item[1]

            if action_id in self.list_moveto:
                moveto = self.list_moveto[action_id]
                pyautogui.moveTo(moveto['x'], moveto['y'])

            elif action_id in self.list_dragto:
                dragto = self.list_dragto[action_id]
                pyautogui.mouseDown()
                pyautogui.moveTo(dragto['x'], dragto['y'])
                pyautogui.mouseUp()

            elif action_id in self.list_clicks:
                mouse_click = self.list_clicks[action_id]
                if mouse_click["type"] == "double":
                    pyautogui.doubleClick()
                elif mouse_click["type"] == "triple":
                    pyautogui.tripleClick()
                else:
                    pyautogui.click(button=mouse_click["type"], clicks=mouse_click["clicks"])

            elif action_id in self.list_texts:
                text_content = self.list_texts[action_id]["text"]
                pyperclip.copy(text_content)
                pyautogui.hotkey("ctrl", 'v')

            elif action_id in self.list_urls:
                url = self.list_urls[action_id]["url"]
                webbrowser.open(url, new=1)

            elif action_id in self.list_hotkeys:
                hotkey = self.list_hotkeys[action_id]["key"].split("+")
                hotkey = [h.strip() for h in hotkey]
                pyautogui.hotkey(*hotkey)

            elif action_id in self.list_messages:
                content = self.list_messages[action_id]["content"]
                messagebox.showinfo("Message", content, parent=self)

            elif action_id in self.list_scroll:
                step = int(self.list_scroll[action_id]["step"])
                pyautogui.vscroll(step)

            elif action_id in self.list_locate:
                image = self.list_locate[action_id]["path"]
                try:
                    x, y = pyautogui.locateCenterOnScreen(image, grayscale=True, confidence=0.7)
                    # x, y = pyautogui.center(locate)
                    pyautogui.moveTo(x, y)
                except pyautogui.ImageNotFoundException:
                    print("Image not found")
            
            elif action_name == "Wait":
                time.sleep(self.list_wait[action_id]["sleep"])
            
            self.ma_treeview.selection_remove(action)

        if self.is_loop_on_actions:
            self.__automation()

        self.lockButton(False)
        self.ma_btn_run_action.configure(text="Run", bg=self["bg"])
        self.terminate_automation = False
    
    def waitBeforStartAutomation(self):
        text = self.ma_btn_run_action.cget("text")

        if text == "3":
            self.__automation()
            return

        if not str.isdigit(text):
            self.ma_btn_run_action.configure(text='1')
        else:
            self.ma_btn_run_action.configure(text=str(int(text) + 1))
        
        time.sleep(1)
        self.waitBeforStartAutomation()
    
    def startAutomation(self, is_loop: bool=False):
        self.is_loop_on_actions = is_loop
        self.lockButton()
        thread_check = Thread(target=self.checkButtonStopped)
        thread_check.start()
        thread = Thread(target=self.waitBeforStartAutomation)
        thread.start()
    
    def deleteActionFromTable(self, event):
        items = self.ma_treeview.selection()
        if items:
            for row in items:
                self.ma_treeview.delete(row)
            self.updateIdActions()
    
    def updateIdActions(self):
        old_values = self.ma_treeview.get_children()

        for new_index, row in enumerate(old_values, start=1):
            # get value from row
            row_value = self.ma_treeview.item(row)["values"]
            # change id event
            row_value[0] = new_index
            # update row
            self.ma_treeview.item(row, values=row_value)
        
        # set last id event
        self._action_counter = len(old_values) if old_values else 1

######################################################################################
###################### Icon in taskbar ###############################################
######################################################################################

    def on_quit(self, icon, item):
        """Quit the application."""
        self.terminate_schedule = False
        icon.stop()
        self.destroy()

    def show_window(self, icon, item):
        """Show the tkinter window."""
        self.after(0, self.deiconify)

    def hide_window(self):
        """Hide the tkinter window."""
        self.withdraw()

    def start_tray(self):
        """Start the system tray icon."""
        image = Image.open(__IMAGE_ICON__)
        icon = Icon(
            "ActionAutomator",
            image,
            menu=Menu(
                MenuItem("Show Window", self.show_window),
                MenuItem("Quit", self.on_quit)
            )
        )
        icon.run()

if __name__ == "__main__":
    root = Application()
    root.mainloop()