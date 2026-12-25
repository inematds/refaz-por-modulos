# Rehaz por módulos

[![Rehaz por módulos](guia/assets/banner-es.jpg)](https://inematds.github.io/refaz-por-modulos/guia/es/)

[Guía de uso](https://inematds.github.io/refaz-por-modulos/guia/es/) · [Português](README.md) · [English](README.en.md) · [Español](README.es.md)

**Tres perspectivas disponibles.** El itinerario está en la guía, el manual en [PLAYBOOK.es.md](PLAYBOOK.es.md) y el kit ejecutable en este repositorio.

🎬 Vídeos en preparación.

[Construir desde cero (playbook)](PLAYBOOK.es.md) · [Licencia MIT](LICENSE) · v1.0.0

Puedes tomar un comportamiento que viste en una demostración pública y crear una aplicación propia con piezas intercambiables. El kit compara repositorios Git locales por módulo y organiza el ensayo antes de la grabación. En el ejemplo, el mismo archivo de tareas alimenta dos formatos de informe.

```sh
./relatorio exemplos/tarefas.txt
./relatorio --formato quadro exemplos/tarefas.txt
```

```text
Total: 4 | Concluídas: 2 | Pendentes: 2
Em aberto (2 de 4)
- Reservar a sala
- Enviar os convites
```

Esta es la demostración pública de referencia del ejercicio. La salida anterior muestra dos ejecuciones. También puedes usar la entrada estándar. Cada línea UTF-8 comienza con `[ ]`, `[x]` o `[X]`, seguido de un espacio y una descripción. Las líneas vacías se ignoran. Si una tarea no es válida, se interrumpe el informe y se indica la línea.

## Cuánto cuesta

La guía y el kit son gratuitos y abiertos. Los programas se ejecutan en tu computadora, sin cobro por uso. La IA es opcional: para usar las instrucciones listas, necesitas tener una suscripción a Claude Code o a Codex. Consulta el precio en el sitio oficial.

- **🧠 IA:** Si quieres, lee la demostración, escribe el plan, sugiere piezas, ordena lo que pide quien va a usar la app y ayuda en el ensayo. Esto consume el límite de tu plan.
- **⚙️ Programa, sin IA:** Compara las copias locales de los proyectos, genera los informes, arma la lista del ensayo y ejecuta las pruebas. No consume IA.

## Qué incluye el kit

Este kit te ayuda a comparar proyectos de código abierto, cambiar una pieza de la app sin rehacer el resto y revisar la demostración antes de grabar. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Comparador de proyectos](comparar-repos)**: muestra en una tabla qué archivos de cada proyecto coinciden con las piezas buscadas y señala licencias y pruebas por revisar.
- **[Mapa de piezas](exemplos/mapa.yaml)**: le indica al comparador qué nombres de archivo buscar para cada pieza; tú cambias los nombres por los de tu caso.
- **[Lista de verificación del ensayo](ensaio-demo)**: convierte tu guion en una lista de pasos y suma los aciertos, las fallas y los pendientes que anotaste.
- **[App de ejemplo con pieza intercambiable](relatorio)**: lee una lista de tareas y muestra los totales o los nombres de las tareas pendientes, según el formato elegido.
- **[Dos piezas de salida](amostras)**: reciben los mismos datos y arman textos distintos: una línea de totales o un cuadro de nombres.

**Lo que viene incluido**

- **[Playbook con instrucciones para la IA](PLAYBOOK.es.md)**: enseña a armar el kit desde la carpeta vacía y trae siete instrucciones listas para guiar a la IA en cada etapa.
- **[Guion de ensayo y registros](exemplos)**: muestran cómo escribir cada paso y anotar lo que se vio, con una ronda correcta y otra con una falla intencional.
- **[Lista de tareas inventada](exemplos/tarefas.txt)**: trae cuatro tareas ficticias para que pruebes la app sin usar datos personales.
- **[Creador de proyectos de práctica](materializar)**: crea dos pequeños proyectos con historial de Git, listos para que practiques la comparación.
- **[Pruebas del kit](test_kit.py)**: revisan los programas del kit con casos correctos e incorrectos, como una lista inválida y un registro incompleto.

## El proceso, de principio a fin

Usa Linux con Python 3.10+, Git 2.39+ y PyYAML 6 ya disponibles. Ejecuta los comandos en la raíz del repositorio. El kit funciona localmente, sin servicios ni credenciales.

1. Prepara dos alternativas didácticas. Ejecuta `D=$(mktemp -d)` y `./materializar "$D"`. El script crea una revisión de Git en cada copia temporal. Repite el paso para comprobar que obtienes los mismos identificadores.
2. Dos observadores leen por separado la demostración anterior. Usa `./ensaio-demo exemplos/demo.yaml` para comparar las notas con los tres criterios.
3. Define tu propio plan. Comprueba con `cat exemplos/tarefas.txt` qué líneas se deben contar y qué nombres deben aparecer.
4. El script genera la matriz con `./comparar-repos exemplos/mapa.yaml "$D/linha" "$D/quadro"`. Usa `cat "$D/linha/LICENSE" "$D/quadro/LICENSE"` para leer las licencias y revisar los avisos antes de elegir.
5. Prioriza las solicitudes públicas que aporten evidencia. En el ejercicio, compara la solicitud simulada de ver los nombres con la salida de `./relatorio exemplos/tarefas.txt`.
6. Cambia el módulo con `./relatorio --formato quadro exemplos/tarefas.txt`. El agente o la persona observa la salida. Consulta el registro anterior con `./ensaio-demo exemplos/demo.yaml --registro exemplos/registro.yaml`. Ejecuta `python3 -m unittest -v` para probar el kit y `python3 -m unittest discover -v -s amostras/quadro` para probar la muestra.

## Cómo leer la matriz

Pasa como argumentos el YAML y una o más raíces de repositorios Git locales con `.git`. Las columnas R1, R2, etc. siguen el orden de los argumentos. El mapa solo contiene `modulos`. Cada nombre apunta a una lista de patrones de ruta llamados globs. Basta con que coincida uno de los patrones de la lista. Consulta [el mapa](exemplos/mapa.yaml).

- Usa rutas relativas a la raíz con `/`. El patrón distingue entre mayúsculas y minúsculas. `*` representa parte de un nombre, `?` representa un carácter y `**` ocupa un segmento completo y abarca cero o más directorios. Usa comillas. Las clases entre corchetes y las rutas con `..` no son válidas.
- El script resuelve HEAD, la revisión actual, y pasa su identificador a `git ls-tree -r -l -z`. Suma los bytes de los archivos versionados en esa revisión. Para los enlaces, cuenta el tamaño del texto de la ruta de destino. Omite los submódulos, los cambios locales y los archivos ajenos a la revisión.
- Un guion indica que ninguna ruta coincidió. Los nombres indican dónde investigar. La matriz no evalúa la calidad ni confirma la función.
- La búsqueda de nombres como LICENSE y COPYING, de avisos como NOTICE y de directorios `licenses` señala documentos para su revisión manual. El inventario busca nombres como `test_*.py` y `*.spec.js`, y carpetas `tests`. Ambas búsquedas pueden omitir archivos o incluir resultados irrelevantes.
- La comparación solo consulta metadatos. No importa módulos de los repositorios, no ejecuta sus pruebas ni descarga objetos ausentes. La aplicación solo usa el código fuente propio de `amostras/`. Las copias temporales sirven para la inspección.

## Cómo registrar lo que observaste

Usa [el guion](exemplos/demo.yaml) y crea un archivo nuevo siguiendo [el registro de ejemplo](exemplos/registro.yaml). Cada paso tiene `id`, `acao` y `esperado`. Cada observación tiene el mismo `id`, `autor` (`humano` o `agente`), `status` (`ok` o `falha`) y una `evidencia` visible. Registra la salida concreta. Omite los pasos que aún no tengan observaciones. Si no hay observaciones, genera solo la lista de comprobación.

Los ID tienen entre 1 y 64 caracteres. Empiezan con una letra ASCII o un dígito. En las posiciones siguientes también se admiten guiones y guiones bajos. Usa valores de texto de una sola línea. Pon los números y los valores booleanos entre comillas. El lector usa `safe_load` de PyYAML y rechaza claves duplicadas, campos adicionales, alias y listas vacías. Evita ejecutar comandos procedentes de un YAML. El ensayo muestra texto y resume las declaraciones. No verifica la veracidad de la evidencia.

| Código | Significado |
|---|---|
| 0 | Comando completado. En el ensayo, se generó la lista de comprobación o el registro indica que todos los pasos están OK |
| 1 | Se declaró al menos un fallo, aunque queden pasos pendientes |
| 2 | Entrada no válida, problema con un archivo o error de Git |
| 3 | Registro parcial sin fallos declarados |

Para reproducir el fallo intencional, pide que se muestren los nombres y usa `--formato linha`. Consulta `./ensaio-demo exemplos/demo.yaml --registro exemplos/falha.yaml`. La salida muestra un fallo y dos pasos pendientes.

Ensayo con interacción por voz en [teste-voz-sozinho](https://inematds.github.io/teste-voz-sozinho/guia/).

Documentación de los formatos y de la licencia. [Git ls-tree](https://git-scm.com/docs/git-ls-tree), [PyYAML](https://pyyaml.org/wiki/PyYAMLDocumentation) y [Licencia MIT](https://opensource.org/license/mit).