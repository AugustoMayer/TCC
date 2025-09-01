import gui.window_controller
import ttkbootstrap as ttk
print("Iniciando Sistema...")

print("Sistema iniciado!")
master = ttk.Window(themename="darkly")
master.title("Segmentador")
master.geometry("1080x720")
master.state("zoomed") # Full Screen

contentFrame = ttk.Frame(master)
vManager = gui.window_controller.Manager(contentFrame)

contentFrame.pack(fill="both", expand=True)
vManager.showView("home")
master.mainloop()
