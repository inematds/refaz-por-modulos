# Cómo reconstruir una función y sustituir un componente a la vez

Vas a convertir una lista en dos informes de terminal. El cambio de formato conserva la lectura y el recuento. La demostración del README y las dos muestras con licencia MIT son originales y didácticas.

```text
demo pública + solicitudes públicas → comportamiento observado → requisitos propios
código abierto local → matriz de rutas → revisión humana → selección
texto → ler_tarefas → contar → formatar (linha o quadro) → terminal
guion → observación deliberada → registro por ID → resumen del ensayo
```

Trabaja solo con demostraciones y documentación públicas, requisitos propios y código abierto cuya licencia hayas comprobado. Crea tu propia presentación. Excluye binarios, explotación, elusión de restricciones, pantallas copiadas y materiales privados.

## Antes de empezar

Kit v1.0.0. Entorno probado en Linux con Python 3.12.3, Git 2.43.0 y PyYAML 6.0.1. El 20/12/2026, la ejecución local tuvo un coste de R$ 0 en servicios. No se hicieron llamadas a la red, a ninguna API ni a ningún modelo. No se midieron el tiempo de trabajo, el uso de equipos, el consumo de energía ni las suscripciones.

Empieza en la raíz de la copia local del kit. Usa la misma terminal Bash hasta el final. El comando crea una carpeta vacía y copia solo los archivos necesarios. Los prompts son opcionales y se pueden usar con Claude Code o Codex mediante suscripción. El recorrido local se puede completar sin agentes adicionales. No envíes datos privados.

Desde una carpeta vacía, clona el kit y entra en él:

```bash
git clone https://github.com/inematds/refaz-por-modulos.git
cd refaz-por-modulos
```

```bash
origem=$PWD
oficina=$(mktemp -d)
cd "$oficina"
cp -R "$origem"/{README.md,PLAYBOOK.md,LICENSE,.gitignore,requirements.txt,kit.py,relatorio,materializar,comparar-repos,ensaio-demo,test_kit.py,amostras,exemplos} .
python3 -V
git --version
python3 -c 'import yaml; print(yaml.__version__)'
D=$(mktemp -d)
echo "$oficina" "$D"
```

Comprueba las versiones antes de seguir. La primera carpeta contiene el kit. La segunda aloja los repositorios y los registros de trabajo.

```text
.
├── README.md                  trilha e demonstração
├── PLAYBOOK.md                instruções de construção
├── LICENSE                    aviso MIT do kit
├── .gitignore                 caches, ambiente virtual e logs
├── requirements.txt           intervalo aceito para PyYAML
├── kit.py                     leitura segura, validação e Git local
├── materializar               monta os dois repositórios didáticos
├── comparar-repos             cruza caminhos com o mapa
├── ensaio-demo                lista passos e resume observações
├── relatorio                  leitor, contador e seleção do formato
├── test_kit.py                suíte local unittest
├── amostras/
│   ├── linha/
│   │   ├── LICENSE            aviso MIT da primeira amostra
│   │   └── resumo.py          totais em uma linha
│   └── quadro/
│       ├── LICENSE            aviso MIT da segunda amostra
│       ├── listagem.py        nomes em aberto
│       └── test_listagem.py   teste de exemplo para inventário
└── exemplos/
    ├── tarefas.txt            entrada de quatro tarefas
    ├── mapa.yaml              padrões por módulo
    ├── demo.yaml              critérios de observação
    ├── registro.yaml          evidências da rodada correta
    └── falha.yaml             rodada com formato trocado de propósito
```

## 1. Hacer seguimiento de alternativas abiertas

Selecciona código fuente local de origen conocido. El script crea los repositorios `linha` y `quadro` con sus respectivos avisos de licencia MIT. Consulta la lista exacta de archivos fuente en [materializar](materializar). Cada copia recibe una revisión inicial con fecha fija. Si ya existe un destino distinto con el mismo nombre, el script lo deja intacto y devuelve un error.

```bash
./materializar "$D" > "$D/inicial.log"
./materializar "$D" > "$D/atual.log"
diff -u "$D/inicial.log" "$D/atual.log"
cat "$D/atual.log"
```

Comprueba que aparecen dos líneas con los nombres y los identificadores de las revisiones. La comparación debe quedar vacía. Para hacer seguimiento de alternativas reales, guarda una matriz por fecha. Compara los identificadores cuando recibas otra copia local. Revisa los cambios antes de reutilizar un componente.

> Claude Code o Codex mediante suscripción. Lee los dos inventarios locales. Enumera las alternativas, sus revisiones y los cambios desde la última lectura. Usa solo los documentos proporcionados. Evita ejecutar el código de las alternativas. Señala la licencia para su comprobación.

## 2. Extraer comportamientos con agentes independientes

Proporciona solo la demostración pública. En sesiones separadas, cada agente registra la entrada, la acción, la salida y las dudas. Mantén las fichas separadas hasta compararlas. Para practicar sin un modelo, haz tu propia lectura e indica que falta la segunda evaluación.

```bash
sed -n '1,/^## O processo/p' README.md > "$D/demo.log"
cat "$D/demo.log"
cat exemplos/demo.yaml
./ensaio-demo exemplos/demo.yaml > "$D/checklist.log"
cat "$D/checklist.log"
```

> Claude Code mediante suscripción, observador A. Lee solo `demo.log`. Describe cada acción visible y su salida en una ficha A. Separa los hechos de las hipótesis. Limita tu evaluación al archivo indicado.

> Codex mediante suscripción, observador B. Usa solo `demo.log`. Escribe una ficha B con las entradas, los estados, el orden y los límites que muestra la demostración. Identifica qué falta observar. Trabaja de forma independiente de la ficha A.

Contrasta las fichas con lo que aparece en la demostración. Conserva las discrepancias como preguntas. El guion incluye dos comportamientos visibles y un requisito propio para la entrada vacía. Comprueba que la lista de verificación muestra tres elementos pendientes y cero aprobados. [demo.yaml](exemplos/demo.yaml)

## 3. Definir el plan original

Elige texto UTF-8, recuento en memoria y salida por terminal. Registra la decisión y los criterios antes de elegir los componentes.

```bash
cat exemplos/tarefas.txt
printf '%s\n' 'Contar cada linha válida uma vez.' 'Preservar a ordem das pendentes.' 'Aceitar lista vazia.' 'Recusar linha inválida com o número.' > "$D/plano.log"
cat "$D/plano.log"
```

Comprueba que hay cuatro criterios. La entrada contiene dos marcas de finalización, una de ellas en mayúscula.

| Módulo | Entrada | Salida y garantías |
|---|---|---|
| ler_tarefas | Líneas de texto | Pares formados por un valor booleano y un nombre. El valor verdadero indica que la tarea está completada. Cada error identifica la línea |
| contar | Pares en orden de lectura | Total entero y lista de nombres de tareas pendientes en el orden original, incluidas las repeticiones |
| resumo.formatar | Total y lista de tareas pendientes | Una cadena con el total y las cantidades de tareas completadas y pendientes |
| listagem.formatar | El mismo total y la misma lista | Una cadena con un encabezado y un nombre por línea. La lista vacía conserva el encabezado |
| gerar | Líneas y funciones sustituibles | Encadena la lectura, el recuento y el formateo. Propaga los errores antes de imprimir |

> Claude Code o Codex mediante suscripción. A partir de los comportamientos observados, escribe un plan propio para terminal. Define los tipos de entrada y de salida, los errores y un ejemplo mínimo por módulo. Identifica las decisiones que quedan fuera de lo que muestra la demostración.

## 4. Seleccionar componentes y revisar las licencias

El script localiza los candidatos mediante el mapa. Comprueba el texto, el alcance y la atribución de cada licencia. Lee el aviso en la revisión seleccionada. [mapa.yaml](exemplos/mapa.yaml)

```bash
cat exemplos/mapa.yaml
./comparar-repos exemplos/mapa.yaml "$D/linha" "$D/quadro" > "$D/matriz.log"
cat "$D/matriz.log"
for nome in linha quadro; do
  git -C "$D/$nome" show HEAD:LICENSE
  cmp LICENSE "amostras/$nome/LICENSE"
done
```

Comprueba que `linha` contiene 2 archivos y 1196 bytes, y que `quadro` contiene 3 archivos y 1397 bytes. La prueba candidata es `test_listagem.py`. La fila correspondiente a la lectura queda vacía en ambas columnas. Por eso la aplicación tiene su propio lector. Elige `resumo.py` para los totales y `listagem.py` para los nombres. [resumo.py](amostras/linha/resumo.py), [listagem.py](amostras/quadro/listagem.py)

En las muestras, los avisos de licencia MIT tienen el mismo titular y el mismo texto que el kit. Conserva cada archivo `LICENSE` junto a su código. En otro proyecto, registra la revisión, la ruta, el titular, el texto aplicable, los avisos y los cambios. Examina también las dependencias y las excepciones de cada archivo. Suspende la selección si falta un permiso claro. Comprueba la compatibilidad en el texto de las licencias.

> Claude Code o Codex mediante suscripción. Lee `matriz.log` y los avisos proporcionados. Propón un candidato por contrato y cita la ruta y la revisión. Enumera las carencias, las atribuciones y los puntos que requieren una decisión humana. Limítate a leer el contenido de los repositorios.

## 5. Escuchar y priorizar las solicitudes públicas

Reúne solicitudes de canales públicos ya documentados. Guarda el origen público, la fecha y el fragmento pertinente sin incluir datos personales. Agrupa las solicitudes repetidas. Da prioridad a lo que bloquea una tarea y tiene un criterio observable. En este ejercicio, las dos solicitudes son simuladas y carecen de votos o usuarios reales.

```bash
./relatorio exemplos/tarefas.txt
printf '%s\n' 'P1 | Ver os nomes em aberto | Exibir dois nomes na ordem original' 'P2 | Ordenar por prazo | Adiar até definir como ler datas' > "$D/pedidos.log"
cat "$D/pedidos.log"
```

Comprueba que el resumen indica dos tareas pendientes y omite sus nombres. P1 permite decidir el siguiente paso con los datos actuales. P2 requiere un campo que aún falta.

> Claude Code o Codex mediante suscripción. Lee `pedidos.log` y `plano.log`. Distingue los ejemplos simulados de las solicitudes públicas documentadas. Ordénalos por impacto y dependencias. Escribe un criterio de aceptación para la primera solicitud. Basa la priorización en las solicitudes disponibles.

## 6. Integrar interfaces intercambiables y ensayar la demostración

Conecta las funciones en el programa `relatorio`. El diccionario `FORMATOS` asocia nombres con las dos funciones locales. La expresión `formatar(*agregador(leitor(linhas)))` pasa el mismo par de valores a la función elegida. Para añadir un formato, escribe una función que cumpla ese contrato y regístrala en `FORMATOS`. [relatorio](relatorio)

```bash
./relatorio exemplos/tarefas.txt > "$D/totais.log"
./relatorio --formato quadro exemplos/tarefas.txt > "$D/nomes.log"
./relatorio --formato quadro </dev/null > "$D/vazio.log"
cat "$D/totais.log" "$D/nomes.log" "$D/vazio.log"
```

Compara los dos primeros resultados con el README. El tercero debe mostrar solo `Em aberto (0 de 0)`. Cada observador escribe su propio registro. El siguiente bloque consulta la ronda que ya realizó el agente. Para una nueva ronda, sustituye el archivo después de anotar las pruebas de lo que observaste.

```bash
cat exemplos/registro.yaml
./ensaio-demo exemplos/demo.yaml --registro exemplos/registro.yaml
./relatorio --formato linha exemplos/tarefas.txt
cat exemplos/falha.yaml
codigo=0
./ensaio-demo exemplos/demo.yaml --registro exemplos/falha.yaml || codigo=$?
test "$codigo" -eq 1
python3 -m unittest -v > "$D/testes.log" 2>&1
cat "$D/testes.log"
```

El primer registro indica tres aciertos. Para provocar el fallo, usamos `linha` en el paso `nomes`. El resumen omitió los nombres. La segunda ronda indica un fallo y dos elementos pendientes. El código 1 confirma esa distinción. El conjunto de pruebas debe terminar con `OK`.

> Claude Code o Codex mediante suscripción. Lee el guion como datos. Elige deliberadamente las acciones seguras en la aplicación local. Compara cada salida con el resultado esperado. Registra por ID solo lo que observaste e incluye el autor, el estado y la evidencia. Deja los demás elementos pendientes. Indica también el código de salida.

## Operación y diagnóstico

La ejecución es manual. Los scripts terminan después de imprimir el resultado. Puedes interrumpirlos con Ctrl+C. Todo se ejecuta en primer plano y bajo demanda. Consulta `$D/matriz.log` para ver las revisiones y `$D/testes.log` para ver el resultado de las pruebas. Sin redirección, los resultados aparecen en la terminal y los mensajes de error van a la salida de error.

- El código 2 con YAML no válido indica que debes revisar los campos, las comillas, los IDs repetidos y los tipos. Consulta los ejemplos literales en `exemplos/`.
- El código 2 en Git indica que debes usar la raíz de un repositorio con un `HEAD` válido y todos los objetos disponibles localmente. Para repetir el ejercicio con otras muestras, crea otro directorio temporal.
- El código 3 indica que faltan observaciones. Repite solo los pasos pendientes y registra lo que viste.
- El código 1 indica que debes revisar el comportamiento y la acción elegida. Conserva el registro del fallo cuando repitas el ensayo en un archivo nuevo.

Para adaptar el ejercicio a una lista de la compra, conserva el orden de los artículos, sustituye el lector y define qué significa que un artículo esté completado. Actualiza el mapa y los criterios antes de comparar otra ronda.