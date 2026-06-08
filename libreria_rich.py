from rich import print as rprint
#sentencia PRINT
nums_list = [1, 2, 3, 4]
rprint(nums_list)
nums_tuple = (1, 2, 3, 4)
rprint(nums_tuple)
nums_dict = {'nums_list': nums_list, 'nums_tuple': nums_tuple}
rprint(nums_dict)
bool_list = [True, False]
rprint(bool_list)

#CONSOLE -> mas funciones para aplicar estilos al texto
from rich.console import Console
console = Console()#crea un objeto, console() es una instancia
console.print("ESTO ES UN TEXO NORMAL")
console.print("ESTO ES UN TEXO NORMAL", style="bold underline")
console.print("ESTO ES UN TEXO COLOR AZUL", style="red")
console.print("ESTO ES UN TEXO COLOR AZUL", style="red on white", justify="center")
#MARKUP -> Sitema de Marcad0[][/]
console.print("Esto es un texot de [#FFB357]ejemplo[/] para mirar como funciona el [bold green]sistema de Marcado[/]")
#TEXTO
from rich.text import Text
text = Text("hola mundo")
text.stylize("bold italic underline #7cafc5",0,3)
rprint(text)

#TEMAS
from rich.theme import Theme
tema_personalizado = Theme ({"exitoso" : "green", "error" : "bold red"})
tema_personalizado2 = Theme ({"advertencia" : "yellow", "ok" : "bold blue"})

console = Console(theme=tema_personalizado)

console.print("Operacion Exitosa", style="exitoso")
console.print("Operacion Fallida", style="error")

#Emojis
console.print(":thumbs_up: Archivo <descargaoo!")
console.print("🐯🐯")

#CONSOLE.LOG
import time
from rich.console import Console

console = Console()#saco copia del objeto

for i in range(10):
  console.log(f"depurando codigo ..{i}")
  time.sleep(0.2)#espera 0.6 segundos
  
#TABLAS
from rich.table import Table
table = Table(title="lista de Tareas")
#Columnas
table.add_column("Numero", style = "cyan", justify="center")
table.add_column("Tarea", style = "magenta", justify="center")
table.add_column("Estado", style ="green", justify="center")
#filas
table.add_row("1", "Estudiar Python", "Pendiente ⌚")
table.add_row("2", "Estudiar Java", "Pendiente ⌚")
table.add_row("3", "Estudiar C++", "Pendiente ⌚")
console.print(table)

#Barra de Progreso
import time
from rich.progress import Progress

with Progress () as progress:
  task = progress.add_task ("[green]Processing...", total=100)
  while not progress.finished:
    progress.update(task, advance=1)
    time.sleep(0.5)..