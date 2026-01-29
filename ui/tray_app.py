import pystray
from PIL import Image
import sys

def run_tray(stop_callback):
    def exit_app(icon, item):
        stop_callback()
        icon.stop()
        sys.exit(0)

    icon = pystray.Icon(
        "BehaviorAuth",
        Image.new("RGB", (64, 64), color="black"),
        menu=pystray.Menu(
            pystray.MenuItem("Exit", exit_app)
        )
    )
    icon.run()
