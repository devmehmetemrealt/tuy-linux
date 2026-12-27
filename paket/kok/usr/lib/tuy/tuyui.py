"""Tüy uygulamalarının ortak görünümü."""
import gi
gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, Gtk

CSS = b"""
* { font-family: Inter, sans-serif; }
window.tuy, window.tuy headerbar { background: #171c26; color: #eef2f7; }
window.tuy decoration { border: none; box-shadow: none; background: transparent; }
window.tuy headerbar { border: none; box-shadow: none; min-height: 40px; }
window.tuy button { background: #252c3a; color: #eef2f7; border: none; box-shadow: none; text-shadow: none; border-radius: 10px; padding: 6px 12px; }
window.tuy button:hover { background: #33405a; }
window.tuy entry { background: #252c3a; color: #eef2f7; border: 1px solid #33405a; border-radius: 12px; padding: 8px; box-shadow: none; }
window.tuy textview text { background: #11151d; color: #eef2f7; }
window.tuy notebook header, window.tuy notebook stack { background: #11151d; border: none; }
window.tuy iconview, window.tuy list, window.tuy list row { background-color: #11151d; color: #eef2f7; }
window.tuy iconview:selected { background-color: #33405a; border-radius: 10px; }
window.tuy notebook tab label { color: #eef2f7; }
window.tuy progressbar trough, window.tuy progressbar progress { min-height: 8px; border-radius: 4px; border: none; }
window.tuy progressbar progress { background: #6cb8f6; }
"""

def apply_style(window):
    Gtk.Settings.get_default().set_property("gtk-application-prefer-dark-theme", True)
    provider = Gtk.CssProvider()
    provider.load_from_data(CSS)
    Gtk.StyleContext.add_provider_for_screen(
        Gdk.Screen.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
    window.get_style_context().add_class("tuy")
