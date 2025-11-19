import tkinter as tk
from tkinter import messagebox, simpledialog
from models import list_slots
from allocate import allocate_slot_to_vehicle, revoke_allocation

CELL_SIZE = 100

class ParkingGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('College Parking Management')
        self.canvas = tk.Canvas(self, width=800, height=600)
        self.canvas.pack()
        tk.Button(self, text='Refresh', command=self.draw).pack()
        self.draw()

    def draw(self):
        self.canvas.delete('all')
        slots = list_slots()
        zones = {}
        for s in slots:
            zones.setdefault(s['zone'], []).append(s)
        x0, y0 = 20, 20
        for zone_idx, (zone, s_list) in enumerate(sorted(zones.items())):
            self.canvas.create_text(x0 + zone_idx*300 + 40, y0, text=f'Zone {zone}', anchor='nw')
            for i, s in enumerate(sorted(s_list, key=lambda z: z['slot_label'])):
                cx = x0 + zone_idx*300 + (i%3)*(CELL_SIZE + 10)
                cy = y0 + 20 + (i//3)*(CELL_SIZE + 30)
                color = {'available':'lightgreen','reserved':'yellow','occupied':'red'}.get(s['status'],'white')
                rect = self.canvas.create_rectangle(cx, cy, cx+CELL_SIZE, cy+CELL_SIZE, fill=color)
                self.canvas.create_text(cx+5, cy+5, anchor='nw', text=f"{s['slot_label']} (id:{s['id']})")
                self.canvas.tag_bind(rect, '<Button-1>', lambda e, sid=s['id']: self.on_click_slot(sid))

    def on_click_slot(self, slot_id):
        action = messagebox.askquestion('Slot Action', 'Allocate (Yes) or Revoke (No)?')
        if action == 'yes':
            vid = simpledialog.askinteger('Vehicle ID', 'Enter vehicle id:')
            try:
                allocate_slot_to_vehicle(slot_id, vid)
                messagebox.showinfo('Success', 'Allocated successfully!')
            except Exception as e:
                messagebox.showerror('Error', str(e))
        else:
            try:
                revoke_allocation(slot_id)
                messagebox.showinfo('Success', 'Revoked successfully!')
            except Exception as e:
                messagebox.showerror('Error', str(e))
        self.draw()

if __name__ == '__main__':
    ParkingGUI().mainloop()
