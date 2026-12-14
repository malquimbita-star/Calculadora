
from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager
from kivymd.uix.button import MDFillRoundFlatButton
from kivymd.uix.label import MDLabel
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.utils import get_color_from_hex
import math


# COLORES
AZUL_OSCURO = get_color_from_hex("#102A43")
AZUL = get_color_from_hex("#247BA0")
AZUL_CLARO = get_color_from_hex("#D9EEFF")
BLANCO = get_color_from_hex("#FFFFFF")
NEGRO = get_color_from_hex("#172B4D")
GRIS = get_color_from_hex("#F1F6FA")
CELESTE = get_color_from_hex("#A8D8F0")


# TARJETA PERSONALIZADA
class Tarjeta(BoxLayout):

    def __init__(self, color=BLANCO, **kwargs):
        super().__init__(**kwargs)

        self.color_tarjeta = color

        with self.canvas.before:
            self.color_fondo = Color(*color)
            self.rectangulo = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(12)]
            )

        self.bind(
            pos=self.actualizar_fondo,
            size=self.actualizar_fondo
        )

    def actualizar_fondo(self, *args):
        self.rectangulo.pos = self.pos
        self.rectangulo.size = self.size


class Calculadora(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.numero = "0"
        self.primer_numero = None
        self.operador = None
        self.nuevo_numero = False
        self.historial = []

        self.md_bg_color = AZUL_CLARO

        principal = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(10)
        )

        # TITULO
        titulo = MDLabel(
            text="MI CALCULADORA",
            halign="center",
            font_style="H5",
            theme_text_color="Custom",
            text_color=AZUL_OSCURO,
            size_hint_y=None,
            height=dp(55)
        )

        principal.add_widget(titulo)

        # PANTALLA
        pantalla_box = Tarjeta(
            color=BLANCO,
            orientation="vertical",
            padding=dp(15),
            spacing=dp(5),
            size_hint_y=None,
            height=dp(145)
        )

        self.operacion_label = MDLabel(
            text="Bienvenido",
            halign="right",
            font_style="Subtitle1",
            theme_text_color="Custom",
            text_color=AZUL,
            size_hint_y=0.35
        )

        pantalla_box.add_widget(self.operacion_label)

        self.pantalla = MDLabel(
            text="0",
            halign="right",
            font_style="H2",
            theme_text_color="Custom",
            text_color=AZUL_OSCURO,
            size_hint_y=0.65
        )

        pantalla_box.add_widget(self.pantalla)
        principal.add_widget(pantalla_box)

        # HISTORIAL
        historial_btn = MDFillRoundFlatButton(
            text="VER HISTORIAL",
            md_bg_color=AZUL_OSCURO,
            text_color=BLANCO,
            pos_hint={"center_x": 0.5}
        )

        historial_btn.bind(
            on_release=self.ver_historial
        )

        principal.add_widget(historial_btn)

        # TECLADO
        teclado = GridLayout(
            cols=4,
            spacing=dp(8),
            padding=dp(3)
        )

        botones = [
            "%", "√", "x²", "1/x",
            "CE", "C", "⌫", "÷",
            "7", "8", "9", "×",
            "4", "5", "6", "−",
            "1", "2", "3", "+",
            "±", "0", ".", "="
        ]

        for texto in botones:

            if texto in ["÷", "×", "−", "+", "="]:
                color = AZUL_OSCURO
                color_texto = BLANCO

            elif texto in [
                "CE", "C", "⌫", "%", "√",
                "x²", "1/x", "±"
            ]:
                color = CELESTE
                color_texto = AZUL_OSCURO

            else:
                color = BLANCO
                color_texto = NEGRO

            boton = MDFillRoundFlatButton(
                text=texto,
                font_size="20sp",
                md_bg_color=color,
                text_color=color_texto,
                size_hint=(1, 1)
            )

            boton.bind(
                on_release=lambda instancia, t=texto:
                self.presionar(t)
            )

            teclado.add_widget(boton)

        principal.add_widget(teclado)
        self.add_widget(principal)

    # FORMATO
    def formato(self, valor):
        if valor == int(valor):
            return str(int(valor))
        return str(round(valor, 10))

    # ACTUALIZAR
    def actualizar(self):
        self.pantalla.text = self.numero

    # BOTONES
    def presionar(self, tecla):

        if tecla.isdigit():

            if self.numero == "Error":
                self.numero = "0"

            if self.nuevo_numero or self.numero == "0":
                self.numero = tecla
                self.nuevo_numero = False
            else:
                self.numero += tecla

        elif tecla == ".":

            if self.nuevo_numero or self.numero == "Error":
                self.numero = "0."
                self.nuevo_numero = False
            elif "." not in self.numero:
                self.numero += "."

        elif tecla == "C":

            self.numero = "0"
            self.primer_numero = None
            self.operador = None
            self.operacion_label.text = ""
            self.nuevo_numero = False

        elif tecla == "CE":

            self.numero = "0"

        elif tecla == "⌫":

            if self.numero != "Error":
                if len(self.numero) > 1:
                    self.numero = self.numero[:-1]
                else:
                    self.numero = "0"

        elif tecla == "±":

            if self.numero != "Error":
                self.numero = self.formato(
                    -float(self.numero)
                )

        elif tecla == "%":

            if self.numero != "Error":
                self.numero = self.formato(
                    float(self.numero) / 100
                )

        elif tecla == "√":

            if self.numero != "Error":
                valor = float(self.numero)

                if valor >= 0:
                    self.numero = self.formato(
                        math.sqrt(valor)
                    )
                else:
                    self.numero = "Error"

        elif tecla == "x²":

            if self.numero != "Error":
                self.numero = self.formato(
                    float(self.numero) ** 2
                )

        elif tecla == "1/x":

            if self.numero != "Error":
                valor = float(self.numero)

                if valor != 0:
                    self.numero = self.formato(1 / valor)
                else:
                    self.numero = "Error"

        elif tecla in ["+", "−", "×", "÷"]:

            if self.numero == "Error":
                return

            self.primer_numero = float(self.numero)
            self.operador = tecla

            self.operacion_label.text = (
                f"{self.numero} {tecla}"
            )

            self.nuevo_numero = True

        elif tecla == "=":

            if self.operador is not None:

                n1 = self.primer_numero
                n2 = float(self.numero)
                signo = self.operador

                if signo == "+":
                    resultado = n1 + n2

                elif signo == "−":
                    resultado = n1 - n2

                elif signo == "×":
                    resultado = n1 * n2

                elif signo == "÷":

                    if n2 == 0:
                        self.numero = "Error"
                        self.actualizar()
                        return

                    resultado = n1 / n2

                resultado_texto = self.formato(resultado)

                operacion = (
                    f"{self.formato(n1)} {signo} "
                    f"{self.formato(n2)} = {resultado_texto}"
                )

                self.historial.append(operacion)

                self.operacion_label.text = (
                    f"{self.formato(n1)} {signo} "
                    f"{self.formato(n2)} ="
                )

                self.numero = resultado_texto

                self.operador = None
                self.primer_numero = None
                self.nuevo_numero = True

        self.actualizar()

    # HISTORIAL MEJORADO
    def ver_historial(self, instancia):

        contenido = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(12)
        )

        # FONDO BLANCO
        with contenido.canvas.before:
            fondo_color = Color(*BLANCO)
            fondo = RoundedRectangle(
                pos=contenido.pos,
                size=contenido.size,
                radius=[dp(15)]
            )

        def actualizar_fondo(*args):
            fondo.pos = contenido.pos
            fondo.size = contenido.size

        contenido.bind(
            pos=actualizar_fondo,
            size=actualizar_fondo
        )

        # ENCABEZADO
        encabezado = MDLabel(
            text="📋  MIS OPERACIONES",
            halign="center",
            font_style="H5",
            theme_text_color="Custom",
            text_color=AZUL_OSCURO,
            size_hint_y=None,
            height=dp(50)
        )

        contenido.add_widget(encabezado)

        subtitulo = MDLabel(
            text="Aquí puedes consultar tus cálculos realizados",
            halign="center",
            font_style="Caption",
            theme_text_color="Custom",
            text_color=AZUL,
            size_hint_y=None,
            height=dp(30)
        )

        contenido.add_widget(subtitulo)

        # LISTA DESPLAZABLE
        scroll = ScrollView(
            do_scroll_x=False
        )

        lista = BoxLayout(
            orientation="vertical",
            spacing=dp(10),
            padding=dp(5),
            size_hint_y=None
        )

        lista.bind(
            minimum_height=lista.setter("height")
        )

        if self.historial:

            for i, operacion in enumerate(
                reversed(self.historial), 1
            ):

                tarjeta = Tarjeta(
                    color=GRIS,
                    orientation="horizontal",
                    padding=dp(12),
                    size_hint_y=None,
                    height=dp(65)
                )

                etiqueta = MDLabel(
                    text=f"{i}.   {operacion}",
                    halign="left",
                    valign="center",
                    font_style="Body1",
                    theme_text_color="Custom",
                    text_color=NEGRO
                )

                tarjeta.add_widget(etiqueta)
                lista.add_widget(tarjeta)

        else:

            vacio = MDLabel(
                text="No hay operaciones todavía.\n¡Realiza tu primer cálculo!",
                halign="center",
                theme_text_color="Custom",
                text_color=AZUL_OSCURO,
                size_hint_y=None,
                height=dp(100)
            )

            lista.add_widget(vacio)

        scroll.add_widget(lista)
        contenido.add_widget(scroll)

        # BOTONES INFERIORES
        botones_box = BoxLayout(
            spacing=dp(12),
            size_hint_y=None,
            height=dp(55)
        )

        borrar = MDFillRoundFlatButton(
            text="BORRAR HISTORIAL",
            md_bg_color=AZUL,
            text_color=BLANCO
        )

        cerrar = MDFillRoundFlatButton(
            text="CERRAR",
            md_bg_color=AZUL_OSCURO,
            text_color=BLANCO
        )

        botones_box.add_widget(borrar)
        botones_box.add_widget(cerrar)

        contenido.add_widget(botones_box)

        # VENTANA BLANCA
        popup = Popup(
            title="HISTORIAL DE OPERACIONES",
            content=contenido,
            size_hint=(0.85, 0.75),
            background="",
            background_color=BLANCO,
            separator_color=AZUL,
            title_color=AZUL_OSCURO,
            auto_dismiss=False
        )

        cerrar.bind(
            on_release=popup.dismiss
        )

        def borrar_historial(instance):
            self.historial.clear()
            popup.dismiss()

        borrar.bind(
            on_release=borrar_historial
        )

        popup.open()


# APLICACION PRINCIPAL
class MiCalculadora(MDApp):

    def build(self):

        self.title = "MiCalculadora"

        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Blue"

        sm = ScreenManager()

        sm.add_widget(
            Calculadora(name="calculadora")
        )

        return sm


MiCalculadora().run()
