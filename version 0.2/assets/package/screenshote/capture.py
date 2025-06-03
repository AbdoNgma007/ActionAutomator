from tkinter import Toplevel, Canvas, BooleanVar
from PIL import ImageGrab
from datetime import datetime
import os
import cv2
import screeninfo

__version__ = "v0.1"


class ScreenShot( Toplevel ):

    def __init__(self, path_output: str=os.getcwd(), scale: float=0.8, monitor=None, color: str="gray", color_remove: str="black",
                 screenshot_oiginal: str=None):
        super(ScreenShot, self).__init__()

        # variables
        self._crop_position = ()
        self._x1 = self._y1 = self._x2 = self._y2 = 0
        self._is_cancel_select = False
        self.__path = path_output
        self.__filename = ""
        self.__scale = scale
        self.__monitor = monitor
        self.__color = color
        self.__color_remove = color_remove
        self.__screenshot_original = screenshot_oiginal
        self.__wait_variable = BooleanVar()

        # monitor
        if self.__monitor:
            self.geometry(f"{self.__monitor.width}x{self.__monitor.height}+{self.__monitor.x}+{self.__monitor.y}")
            self.overrideredirect(True)
        else:
            self.wm_attributes("-fullscreen", True)

        # size
        self.resizable(False, False)
        # opacity
        self.wm_attributes("-alpha", 0.5)
        # remove color
        self.wm_attributes("-transparentcolor", self.__color_remove)
        # top windows
        self.wm_attributes("-topmost", True)
        # background
        self.configure(bg=self.__color)
        self.grab_set()
        # mouse event
        self.bind("<ButtonRelease>", self.__closeWindow)
        # canvas
        self._canvas = Canvas(self, bd=0, highlightthickness=0, bg=self.__color, cursor="plus")
        self._canvas.pack(fill="both", expand=1)
        self._canvas.update()
        # rectangle
        self._canvas.bind("<ButtonPress>", self.__firstPosition)
        self._canvas.bind("<B1-Motion>", self.__secondePosition)
        self._canvas.bind("<Escape>", self.__reset)
        self.wait_variable(self.__wait_variable)


    def __createNewRectangle(self, x1=0, y1=0, x2=0, y2=0):
        self._canvas.delete("all")
        self._rectangle = self._canvas.create_rectangle(x1, y1, x2, y2, fill=self.__color_remove)
    
    def __firstPosition(self, position):
        self._x1 = position.x
        self._y1 = position.y
    
    def __secondePosition(self, position):
        self._x2 = position.x
        self._y2 = position.y
        self.__createNewRectangle(self._x1, self._y1, self._x2, self._y2)

    def __reset(self, event):
        self._is_cancel_select = True
        self._canvas.delete("all")
    
    def __closeWindow(self, event):
        if not self._is_cancel_select:
            x1, y1, x2, y2 = [int(num) for num in self._canvas.coords(self._rectangle)]
            self._crop_position = (x1, y1, x2, y2)
            self.__cropImage()
            self.destroy()
        self._is_cancel_select = False
    
    def __cropImage(self):
        x1, y1, x2, y2 = self._crop_position

        if self.__monitor:
            if self.__monitor.is_primary:
                x1 += self.__monitor.width
                x2 += self.__monitor.width

        dt_screenshot = datetime.now().strftime("%Y%m%d_%I%M%S")
        self.__filename = f"screenshot_{dt_screenshot}.jpg"
        file = os.path.join(self.__path, self.__filename)
        # capture screenshot
        screenshot = ImageGrab.grab(
            all_screens=True if self.__monitor else False
        )
        screenshot.save(file)

        if self.__screenshot_original:
            screenshot.save(self.__screenshot_original)

        screenshot.close()

        # read image
        image = cv2.imread(file)

        # Define scaling factors
        scale_x = self.__scale  # Scale width to 80%
        scale_y = self.__scale  # Scale height to 80%

        # Define interpolation method
        interpolation = cv2.INTER_LINEAR

        # Scale the image
        image = cv2.resize(image, None, fx=scale_x, fy=scale_y, interpolation=interpolation)

        try:
            image = image[y1:y2, x1:x2]
        except cv2.error as error:
            print(error)

        cv2.imwrite(file, image, )
        cv2.destroyAllWindows()

        self.__wait_variable.set(True)

    def getPositions(self) -> tuple:
        # callback: x1, y1, x2, y2
        return self._crop_position

    def getPath(self) -> str:
        # path image output
        return os.path.join(self.__path, self.__filename)
    
    def getFilename(self) -> str:
        # callback file name
        return self.__filename

if __name__ == "__main__": 
    monitors = screeninfo.get_monitors()
    root = ScreenShot(scale=1.0, screenshot_oiginal=os.path.join(os.getcwd(), "original.jpg"), monitor=monitors[1])
    print(root.getPositions())
    root.mainloop()