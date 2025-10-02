import tkinter as tk
from tkinter import ttk


class AutocompleteCombobox(ttk.Combobox):
    def set_completion_list(self, completion_list):
        """Configura la lista de autocompletado"""
        self._completion_list = sorted(completion_list, key=str.lower)
        self["values"] = self._completion_list
        self.bind("<KeyRelease>", self._on_keyrelease)

    def _on_keyrelease(self, event):
        # ejecutar búsqueda con un pequeño retardo
        self.after(50, self._filter_values)

    def _filter_values(self):
        value = self.get().lower()

        if value == "":
            # mostrar todo si no hay nada escrito
            self["values"] = self._completion_list
            return

        # filtrar sin forzar autocompletar
        hits = [elem for elem in self._completion_list if value in elem.lower()]

        # actualizar desplegable sin borrar el texto escrito
        if hits:
            self["values"] = hits
            self.event_generate("<Down>")  # abrir lista filtrada
        else:
            self["values"] = self._completion_list
