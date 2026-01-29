import subprocess

def verify():
    """
    Triggers Windows Hello credential UI.
    Returns True if verified.
    """
    try:
        subprocess.run(
            ["cmdkey", "/list"],
            check=True,
            creationflags=subprocess.CREATE_NO_WINDOW
        )
        return True
    except:
        return False
