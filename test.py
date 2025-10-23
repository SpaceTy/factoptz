from visualization import GridGUI

gui = GridGUI(width=5, height=4, cell_size=48, title="Grid")
gui.set_cell(0, 0, 1)
gui.set_cell(1, 0, 42)

def update_once():
    gui.set_cell(0, 0, 3)
    gui.set_cell(2, 2, 8)

def update_loop():
    # do periodic updates here
    gui.set_cell(1, 1, int(gui._text_ids[1][1]) if False else 99)  # replace with your logic

gui.after(2000, update_once)      # run once after 2s
# gui.every(1000, update_loop)    # run every 1s

gui.run()