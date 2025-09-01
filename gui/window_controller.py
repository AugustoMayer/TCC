from ttkbootstrap import Frame
from .views import createNetwork, homeView, segmentationView, aboutView, loadProjectView, networksListView

class Manager:
    def __init__(self, contentFrame : Frame):
        self.contentFrame = contentFrame
        self.state = None
        
        self.views = {
            "home": homeView.build,
            "segmentation": segmentationView.build,
            "training": createNetwork.build,
            "load_project": loadProjectView.build,
            "about": aboutView.build,
            "networks_list": networksListView.build,
        }
    
    def showView(self, window):
        if self.state == window: return
        
        # Clear content
        for i in self.contentFrame.winfo_children() : i.destroy()
        
        self.views[window](self.contentFrame, self)
        self.state = window