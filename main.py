from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.utils import platform

if platform == 'android':
    from android import vibrator

class RemoteControl(App):
    def build(self):
        Window.clearcolor = (0.72, 0.11, 0.11, 1) # Warna merah
        
        layout = BoxLayout(orientation='vertical', padding=50, spacing=20)
        
        # Judul
        title = Label(text="[b]REMOTE KONTROL[/b]", markup=True, font_size='30sp', color=(1,1,1,1))
        layout.add_widget(title)
        
        # Tombol Getar
        btn_vibrate = Button(text="⚡ GETAR", font_size='20sp', background_color=(0,0,0,1))
        btn_vibrate.bind(on_press=self.vibrate_phone)
        layout.add_widget(btn_vibrate)
        
        # Tombol Lain (Placeholder)
        btn_sholat = Button(text="🕌 MODE SHOLAT", font_size='20sp', background_color=(0,0,0,1))
        layout.add_widget(btn_sholat)
        
        footer = Label(text="OWNER - TIEDSALMON44", font_size='12sp', color=(0.8,0.8,0.8,1))
        layout.add_widget(footer)
        
        return layout
        
    def vibrate_phone(self, instance):
        if platform == 'android':
            vibrator.vibrate(2) # Getar 2 detik
        else:
            print("Getar cuma jalan di Android")

if __name__ == '__main__':
    RemoteControl().run()
  
