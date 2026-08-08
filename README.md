# ¿Cuándo preserva la reducción de dimensionalidad la estructura de clustering?

Barrido sistemático de **17 métodos de reducción de dimensionalidad (más un autoencoder)
× 15 algoritmos de clustering × 2 dimensionalidades × 3 conjuntos de imágenes**, con el
espacio original sin reducir como línea base.

La rejilla completa produce **1 620 combinaciones**, de las cuales 1 433 dan un agrupamiento
evaluable. La ejecución termina sin fallos.

📄 **[Leer el artículo (PDF)](paper/Paper_Final_Mineria_Datos.pdf)**

Proyecto final de Minería de Datos. Maestría en Ciencias de la Computación, CICESE.

---

## La pregunta

> ¿Bajo qué condiciones la reducción de dimensionalidad preserva la estructura de clustering
> significativa de los datos originales?

En el escenario real no hay etiquetas. El analista dispone solo de la figura y de métricas
internas calculadas sobre esa misma figura. La pregunta práctica es entonces: **¿sirve una
métrica interna para elegir un método de reducción?**

## Resultados principales

| Hallazgo | Evidencia |
|---|---|
| La métrica interna predice mal a la externa | Correlación Silhouette y ARI **negativa**: ρ = −0,126 global (p = 1,6 × 10⁻⁶); ρ = −0,363 en MNIST |
| 2D se ve mejor y funciona peor | Silhouette 0,408 (2D) frente a 0,315 (10D). ARI 0,149 (2D) frente a 0,242 (10D) |
| Hay métodos que engañan | LLE-LTSA obtiene Silhouette **1,000** con ARI **0,0003** (índice de engaño 0,9997) |
| «No lineal» no es una categoría útil | t-SNE y UMAP encabezan el ranking (rangos 1,97 y 2,03). LLE-hessian y LLE-LTSA quedan por debajo de una proyección aleatoria |
| Los métodos de densidad inflan el ARI | HDBSCAN alcanza ARI 0,84 evaluando solo el 17 % de los puntos. Por eso se reporta la **cobertura** |

Recomendación práctica, restringida a algoritmos que asignan todos los puntos:

| Conjunto | Mejor combinación | ARI | Línea base | Ganancia |
|---|---|---|---|---|
| MNIST | t-SNE 2D + Bayesian GMM | 0,562 | 0,376 | **+0,186** |
| Fashion-MNIST | UMAP 2D + MiniBatch K-Means | 0,497 | 0,407 | **+0,090** |
| Olivetti | Factor Analysis 10D + Spectral Clustering | 0,552 | 0,516 | **+0,036** |

---

## Reproducir los resultados

### 1. Requisitos

Python 3.9 o superior. El experimento se ejecutó en Windows 11 con Python 3.13 sobre un
procesador AMD de 16 núcleos y 31 GB de RAM. Funciona igual en Linux y macOS.

No hace falta GPU. El autoencoder se entrena en CPU.

### 2. Instalación

```bash
git clone https://github.com/davidgil9302/dimensionality-reduction-clustering.git
cd dimensionality-reduction-clustering

python -m venv venv

# Windows
venv\Scripts\activate
# Linux o macOS
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Ejecución

```bash
jupyter notebook Proyecto_Final.ipynb
```

Ejecutar todas las celdas en orden, de arriba abajo (`Cell` y luego `Run All`).

- **La primera vez descarga unos 200 MB** de OpenML (MNIST y Fashion-MNIST). Las siguientes
  ejecuciones leen de la caché local de scikit-learn.
- **Tiempo total: unas 2,8 horas de cómputo.** La celda más larga es la sección 7 (el
  benchmark completo). Las secciones 9, 10 y 11 añaden entre 20 y 30 minutos.
- Todo se escribe en una carpeta `resultados/` que el notebook crea al vuelo.

### 4. Qué debe salir

Al terminar, `resultados/` debe contener 11 archivos CSV, un `entorno.json` y 28 figuras.
Las cifras de control que permiten verificar que la ejecución fue correcta son:

| Comprobación | Valor esperado |
|---|---|
| Filas totales de la rejilla | 1 620 |
| Filas con ARI válido | 1 433 |
| Fallos registrados | 0 |
| Métodos de reducción que completan | 18 (17 más el autoencoder) |
| Algoritmos de clustering que completan | 15 |

El resumen final del notebook imprime estos números. Si coinciden, la ejecución reprodujo el
experimento del artículo.

### 5. Verificar sin ejecutar nada

La carpeta `resultados/` de este repositorio ya contiene la salida de la ejecución reportada
en el artículo. Cada tabla y cada figura del PDF se puede rastrear hasta un CSV concreto:

| Elemento del artículo | Archivo que lo respalda |
|---|---|
| Correlación Silhouette y ARI (Fig. 1) | `resultados/resultados_completos.csv` |
| Efecto de la dimensionalidad (Fig. 2 y su tabla) | `resultados/resultados_completos.csv` |
| Índice de engaño (Fig. 3 y su tabla) | `resultados/indice_engano.csv` |
| Cobertura por algoritmo | `resultados/resultados_completos.csv`, columnas `n_noise` y `n_muestras` |
| Mejor combinación por conjunto | `resultados/mejores_combinaciones.csv` y `resultados/mejores_combinaciones_cobertura_completa.csv` |
| Ranking de métodos de reducción | `resultados/ranking_reduccion_cobertura_completa.csv` |
| Ranking de algoritmos de clustering | `resultados/ranking_clustering.csv` |
| Validez del submuestreo (Fig. 4) | `resultados/curva_submuestreo.csv` |
| Incrustaciones 2D de MNIST (Fig. 5) | `resultados/figuras/embeddings_mnist.pdf` |
| Sensibilidad a hiperparámetros | `resultados/barrido_tsne.csv` y `resultados/barrido_umap.csv` |
| Estabilidad entre semillas | `resultados/estabilidad.csv` |
| Coste computacional | `resultados/resultados_completos.csv`, columnas `t_dr` y `t_cl` |

### 6. Determinismo

La semilla global es **77** y queda fijada en todos los estimadores que la aceptan. Con las
mismas versiones de las librerías, la ejecución es reproducible bit a bit.

Con versiones distintas puede haber diferencias pequeñas en los decimales, porque scikit-learn
y UMAP cambian detalles numéricos entre versiones. El orden de los métodos y el signo de las
correlaciones se mantienen. Las versiones exactas de la corrida reportada están en
`resultados/entorno.json` y como comentario en `requirements.txt`.

---

## Estructura del repositorio

```
.
├── Proyecto_Final.ipynb        Notebook completo (datos, benchmark, análisis y figuras)
├── requirements.txt            Dependencias
├── paper/
│   ├── Paper_Final_Mineria_Datos.pdf   Artículo final
│   ├── main.tex                        Fuente LaTeX (formato IEEE)
│   └── figs/                           Figuras que usa el artículo
└── resultados/                 Salida de la ejecución reportada
    ├── resultados_completos.csv                      Tabla maestra, una fila por combinación
    ├── ranking_clustering.csv                        Qué algoritmo agrupa mejor
    ├── ranking_reduccion.csv                         Qué método de reducción gana
    ├── ranking_reduccion_cobertura_completa.csv      El ranking citable, sin sesgo de cobertura
    ├── mejores_combinaciones.csv                     Mejor ARI por conjunto, sin restricción
    ├── mejores_combinaciones_cobertura_completa.csv  Mejor ARI con cobertura 1,0
    ├── indice_engano.csv                             Silhouette aparente frente a ARI real
    ├── curva_submuestreo.csv                         Validación del tamaño de muestra
    ├── estabilidad.csv                               Desviación típica entre semillas
    ├── barrido_tsne.csv                              Sensibilidad a la perplejidad
    ├── barrido_umap.csv                              Sensibilidad a n_neighbors y min_dist
    ├── entorno.json                                  Máquina, versiones y configuración
    └── figuras/                                      14 figuras en PDF y PNG
```

## Estructura del notebook

| Sección | Contenido |
|---|---|
| 1 | Importaciones y configuración (aquí están todos los parámetros) |
| 2 | Carga de datos, submuestreo estratificado y normalización |
| 3 | Registro de los 17 métodos de reducción más el autoencoder |
| 4 | Registro de los 15 algoritmos de clustering |
| 5 | Las cuatro métricas (ARI, NMI, Silhouette, Davies-Bouldin) |
| 6 | Línea base: clustering sobre el espacio original |
| 7 | Motor del benchmark (la celda larga) |
| 8 | Diagnóstico de fallos |
| 9 | Validez del submuestreo: la curva N |
| 10 | Barrido de hiperparámetros de t-SNE y UMAP |
| 11 | Estabilidad ante la aleatoriedad (5 semillas) |
| 12 | Análisis y figuras |
| 13 | Informe de entorno y resumen final |

## Configuración

Todo lo que cambia el resultado está en la sección 1 del notebook:

```python
SEED = 77                              # semilla global
N_SUB = 4000                           # muestras por conjunto (Olivetti se usa completo: 400)
DIMENSIONES = [2, 10]                  # dimensionalidades objetivo
SEMILLAS_ESTABILIDAD = [0, 1, 2, 3, 4] # repeticiones del análisis multi-semilla
```

Para una prueba rápida antes de la corrida completa, basta con poner `N_SUB = 500`. El
notebook termina en pocos minutos y produce la misma estructura de salida.

---

## Dos advertencias importantes

### Sobre el submuestreo

MNIST y Fashion-MNIST tienen 70 000 imágenes. Aquí se usan submuestras estratificadas de
4 000, porque MDS, Affinity Propagation, Spectral Clustering e Isomap tienen coste cuadrático
o cúbico en el número de muestras.

**La sección 9 del notebook mide si ese tamaño basta**, en lugar de darlo por supuesto. PCA +
K-Means (+1,6 %) e Isomap + Ward (−3,5 %) ya están estabilizados a N = 4 000. UMAP + K-Means
todavía crece un 5,1 %, así que sus cifras deben leerse como **cota inferior**.

Todos los valores absolutos de ARI corresponden a N = 4 000 y conviene citarlos así.

### Sobre rutas con acentos

`MDS` y `MeanShift` lanzan subprocesos a través de joblib. Si la ruta del proyecto contiene
caracteres no ASCII (por ejemplo la í de «Minería»), en Windows el arranque del subproceso
falla con `UnicodeEncodeError` y esos dos métodos quedan fuera de la rejilla **de forma
silenciosa**.

El notebook lo evita forzando esos dos estimadores a un solo proceso
(`N_JOBS_SEGURO = 1`, sección 1). Son algo más lentos así y se ejecutan siempre, en cualquier
ruta. La ejecución que se reporta aquí incluye ambos métodos.

---

## Cómo citar

```bibtex
@misc{gil2026clustering,
  author = {Gil, Alex},
  title  = {¿Cuándo preserva la reducción de dimensionalidad la estructura de clustering?},
  year   = {2026},
  school = {CICESE},
  note   = {Proyecto final de Minería de Datos},
  url    = {https://github.com/davidgil9302/dimensionality-reduction-clustering}
}
```

## Licencia

[MIT](LICENSE)
