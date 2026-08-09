# -*- coding: utf-8 -*-
"""Genera las diapositivas de resultados con el lenguaje visual del 2do avance."""
import base64, os

BG, TIT, TXT, TENUE = '#141414', '#9bb1bd', '#d5d5d5', '#7f8c9b'
VERDE, AMAR, ROJO, AZUL = '#61ddaa', '#f6bd16', '#ff6b6b', '#78d3f8'

def img(n):
    with open(f'opt/{n}.jpg', 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()

ONDA = ('<svg class="onda" viewBox="0 0 400 400" preserveAspectRatio="none">' +
        ''.join(f'<path d="M{-20+i*14},400 C{60+i*12},{300-i*6} {160+i*10},{330-i*4} '
                f'{420},{120-i*10}" fill="none" stroke="#47525e" stroke-width="1.6"/>'
                for i in range(11)) + '</svg>')

CSS = f"""
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500&family=Inter:wght@300;400;600;700&display=swap');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:{BG}}}
.page{{position:relative;width:1920px;height:1080px;background:{BG};overflow:hidden;
  font-family:Inter,'Segoe UI',sans-serif;color:{TXT}}}
.onda{{position:absolute;width:620px;height:620px;opacity:.55;pointer-events:none}}
.onda.tl{{top:-150px;left:-160px;transform:rotate(180deg)}}
.onda.br{{bottom:-170px;right:-150px}}
h1{{font-family:'Playfair Display',Georgia,serif;font-weight:400;color:{TIT};
  font-size:86px;line-height:1.08;letter-spacing:-.5px;margin-bottom:6px;flex-shrink:0}}
h2{{font-family:'Playfair Display',Georgia,serif;font-weight:400;color:{TIT};font-size:64px}}
.wrap{{position:relative;z-index:2;padding:74px 96px;height:100%;display:flex;
  flex-direction:column;justify-content:center}}
.sub{{font-size:31px;color:{TENUE};margin-top:20px;line-height:1.45;max-width:1500px;flex-shrink:0}}
.fig{{flex:1 1 auto;display:flex;align-items:center;justify-content:center;
  margin-top:38px;min-height:0;overflow:hidden}}
.fig img{{max-width:100%;max-height:100%;object-fit:contain;border-radius:10px;background:#fff}}
.row{{display:flex;gap:38px;align-items:center;flex:1 1 auto;margin-top:44px;
  min-height:0;overflow:hidden}}
.row .fig{{margin-top:0}}
.side{{width:600px;flex-shrink:0}}
.card{{background:#1c1c1c;border:1px solid #2f3941;border-radius:16px;padding:30px 34px;margin-bottom:20px}}
.card .k{{font-size:64px;font-weight:700;line-height:1}}
.card .l{{font-size:25px;color:{TENUE};margin-top:10px;line-height:1.35}}
ul{{list-style:none;margin-top:26px}}
li{{font-size:32px;line-height:1.5;margin-bottom:20px;padding-left:34px;position:relative;color:{TXT}}}
li:before{{content:'';position:absolute;left:0;top:16px;width:14px;height:2px;background:{TIT}}}
.nums{{display:flex;gap:70px;margin:52px 0 10px}}
.num .n{{font-size:132px;font-weight:300;color:#fff;line-height:1}}
.num .c{{font-size:27px;color:{TENUE};margin-top:12px}}
table{{width:100%;border-collapse:collapse;font-size:29px;margin-top:26px}}
th{{color:{AMAR};text-align:left;font-weight:600;font-size:25px;letter-spacing:.6px;
  text-transform:uppercase;padding:0 22px 16px 0;border-bottom:1px solid #2f3941}}
td{{padding:20px 22px 20px 0;border-bottom:1px solid #232323;color:{TXT}}}
.pg{{position:absolute;right:60px;bottom:44px;font-size:24px;color:{TENUE};z-index:3}}
.big{{font-size:44px;line-height:1.3;color:#fff;font-weight:300;flex-shrink:0}}
table,ul,.nums,.card{{flex-shrink:0}}
.hi{{color:{VERDE};font-weight:600}} .warn{{color:{AMAR};font-weight:600}}
.bad{{color:{ROJO};font-weight:600}} .blu{{color:{AZUL};font-weight:600}}
"""

P = []
def page(label, notas, cuerpo, onda='br'):
    o = ONDA.replace('class="onda"', f'class="onda {onda}"') if onda else ''
    P.append(f'<div class="page" data-document-role="page" data-label="{label}" '
             f'data-speaker-notes="{notas}">{o}<div class="wrap">{cuerpo}</div>'
             f'<div class="pg">{len(P)+1}</div></div>')

def figpage(label, titulo, sub, fig, notas, onda='br'):
    page(label, notas, f'<h1>{titulo}</h1><div class="sub">{sub}</div>'
                       f'<div class="fig"><img src="{img(fig)}"></div>', onda)

# ───────────────────────── R1 · la corrida final ─────────────────────────
page('La corrida final',
 'Antes de los resultados, un dato del que estoy contento: cero fallos. En el segundo avance tenia metodos que se caian. Ahora la rejilla se completo entera.',
 f'''<h1>La corrida final</h1>
 <div class="sub">Todo lo que van a ver sale de una sola ejecución, reproducible con semilla fija.</div>
 <div class="nums">
   <div class="num"><div class="n">1 620</div><div class="c">combinaciones</div></div>
   <div class="num"><div class="n">1 433</div><div class="c">con agrupamiento evaluable</div></div>
   <div class="num"><div class="n" style="color:{VERDE}">0</div><div class="c">fallos de ejecución</div></div>
   <div class="num"><div class="n">2,8 h</div><div class="c">de cómputo</div></div>
 </div>
 <div class="sub" style="margin-top:40px">En el segundo avance quedaron 118 fallos y dos métodos
 fuera de la rejilla sin avisar. Esta vez entró todo.</div>
 <div class="row" style="margin-top:52px;align-items:stretch">
   <div class="card" style="flex:1"><div class="k" style="font-size:56px;color:#fff">18</div>
     <div class="l">métodos de reducción<br>17 más un autoencoder</div></div>
   <div class="card" style="flex:1"><div class="k" style="font-size:56px;color:#fff">15</div>
     <div class="l">algoritmos de clustering<br>en 6 familias</div></div>
   <div class="card" style="flex:1"><div class="k" style="font-size:56px;color:#fff">2</div>
     <div class="l">dimensionalidades objetivo<br>2D y 10D</div></div>
   <div class="card" style="flex:1"><div class="k" style="font-size:56px;color:#fff">3</div>
     <div class="l">conjuntos de imágenes<br>más la línea base sin reducir</div></div>
 </div>''', 'tl')

# ───────────────────────── R2 · Silhouette vs ARI ─────────────────────────
page('La metrica interna apunta al reves',
 'Este es el resultado central. Yo esperaba una correlacion debil, cerca de cero. Salio negativa. Eso es otra cosa: significa que cuanto mejor se ve un agrupamiento, peor recupera las clases.',
 f'''<h1>¿Predice lo que veo?</h1>
 <div class="row">
   <div class="fig"><img src="{img('sil_vs_ari')}"></div>
   <div class="side">
     <div class="card"><div class="k bad">&minus;0,126</div>
       <div class="l">Spearman entre Silhouette y ARI<br>sobre 1 433 combinaciones</div></div>
     <div class="card"><div class="k bad">&minus;0,363</div>
       <div class="l">La misma correlación solo en MNIST</div></div>
     <div class="big" style="margin-top:26px">No es que la métrica interna sea ruidosa.<br>
       <span class="bad">Apunta en sentido contrario.</span></div>
   </div>
 </div>''', 'tl')

# ───────────────────────── R3 · 2D vs 10D ─────────────────────────
page('2D se ve mejor y funciona peor',
 'El mismo fenomeno aislado en una sola variable. Es como resumir una novela en un tuit: se lee facilisimo, y por eso mismo perdio lo que la distinguia.',
 f'''<h1>Dos dimensiones se ven mejor<br>y funcionan peor</h1>
 <div class="row">
   <div class="fig"><img src="{img('dim_effect')}"></div>
   <div class="side">
     <table>
       <tr><th></th><th>2D</th><th>10D</th></tr>
       <tr><td>Silhouette</td><td class="warn">0,408</td><td>0,315</td></tr>
       <tr><td>ARI</td><td>0,149</td><td class="hi">0,242</td></tr>
     </table>
     <div class="big" style="margin-top:40px">Comprimir a 2D sube la apariencia
       un <span class="warn">30 %</span><br>y baja el acierto un <span class="bad">38 %</span>.</div>
     <div class="sub" style="margin-top:26px">Si el objetivo es agrupar, y no ilustrar,
       hay que proyectar a diez dimensiones.</div>
   </div>
 </div>''')

# ───────────────────────── R4 · indice de engano ─────────────────────────
page('El indice de engano',
 'Fijense en la barra de arriba. LLE-LTSA saca un Silhouette de uno exacto, el maximo posible, con un ARI de cero. Una figura de manual que no contiene ninguna informacion sobre que digito es cada punto.',
 f'''<h1>El índice de engaño</h1>
 <div class="sub">Silhouette menos ARI. Lo que aparenta, menos lo que entrega.</div>
 <div class="row">
   <div class="fig"><img src="{img('engano')}"></div>
   <div class="side">
     <div class="card" style="border-color:#5a3a3a">
       <div class="l" style="margin:0 0 14px">LLE&#8209;LTSA sobre MNIST en 2D</div>
       <div style="font-size:38px;line-height:1.5">
         Silhouette <span class="warn">1,000</span><br>
         ARI <span class="bad">0,0003</span></div>
       <div class="l" style="margin-top:16px">Grupos perfectos. Cero información de clase.</div>
     </div>
     <div class="big" style="margin-top:24px">Los que inventan separación son los
       <span class="warn">lineales y los de variedad</span>,<br>no t&#8209;SNE ni UMAP.</div>
   </div>
 </div>''', 'tl')

# ───────────────────────── R5 · cobertura ─────────────────────────
page('El sesgo de cobertura',
 'Este resultado no lo tenia planeado, salio de auditar mis propios numeros. Es el estudiante que contesta solo las diez preguntas que se sabe, deja el resto en blanco, y saca diez sobre diez.',
 f'''<h1>Los métodos de densidad<br>hacen trampa sin querer</h1>
 <div class="sub">DBSCAN, HDBSCAN y OPTICS descartan puntos como ruido, y esos puntos no se evalúan.</div>
 <table style="margin-top:40px">
   <tr><th>Lectura ingenua</th><th>ARI</th><th>Puntos evaluados</th><th>Cobertura</th></tr>
   <tr><td>Olivetti · Kernel PCA + DBSCAN</td><td class="warn">1,000</td><td>30 de 400</td><td class="bad">7 %</td></tr>
   <tr><td>MNIST · NMF 10D + HDBSCAN</td><td class="warn">0,839</td><td>700 de 4 000</td><td class="bad">17 %</td></tr>
   <tr><td>Fashion · sin reducir + HDBSCAN</td><td class="warn">0,859</td><td>185 de 4 000</td><td class="bad">5 %</td></tr>
 </table>
 <div class="big" style="margin-top:46px">Toda comparación con métodos de densidad debe reportar
   la <span class="hi">cobertura</span> junto al ARI.<br>
   <span style="font-size:33px;color:{TENUE}">Sin ese dato no comparas algoritmos: comparas subconjuntos distintos.</span></div>''', 'tl')

# ───────────────────────── R6 · ranking reduccion ─────────────────────────
page('El ranking honesto',
 'Con la cobertura controlada, este es el ranking que si se puede citar. Uso rango medio y no ARI medio porque Olivetti tiene cuarenta clases y MNIST diez: promediar mezclaria escalas.',
 f'''<h1>El ranking honesto</h1>
 <div class="sub">Solo con algoritmos que asignan todos los puntos. Ordenado por rango medio.</div>
 <div class="row">
   <div class="fig"><img src="{img('rank_reduccion_cobertura')}"></div>
   <div class="side">
     <div class="card"><div class="k hi" style="font-size:52px">t&#8209;SNE 1,97 · UMAP 2,03</div>
       <div class="l">El tercero queda en 5,90. Es un abismo.</div></div>
     <div class="card"><div class="k bad" style="font-size:52px">15,15 y 15,36</div>
       <div class="l">LLE&#8209;hessian y LLE&#8209;LTSA, por debajo<br>de una proyección aleatoria</div></div>
     <div class="big" style="margin-top:20px">«No lineal» <span class="warn">no es una categoría útil</span>.<br>
       Lo que separa es preservar vecindades.</div>
   </div>
 </div>''')

# ───────────────────────── R7 · ranking clustering ─────────────────────────
figpage('Que algoritmo agrupa mejor', '¿Y qué algoritmo agrupa mejor?',
 'Espectral, Ward, GMM y K-Means empatan dentro del ruido. La elección del algoritmo importa mucho menos que la del método de reducción.',
 'rank_clustering',
 'Miren lo apretados que estan los cuatro primeros: espectral, Ward, GMM y K-Means. La diferencia entre ellos es menor que la dispersion entre semillas. Elegir bien el metodo de reduccion importa mucho mas que elegir el algoritmo.', 'tl')

# ───────────────────────── R8 · heatmaps ─────────────────────────
figpage('Mapa completo', 'El mapa completo',
 'Cada casilla es una combinación de reducción y agrupamiento. Verde es alto ARI, rojo es bajo.',
 'heatmaps',
 'Aqui esta todo el barrido de un vistazo. Lo que quiero que vean son las dos franjas verdes horizontales de t-SNE y UMAP, y como el resto del mapa esta bastante apagado. La estructura no esta repartida: esta concentrada en dos metodos.')

# ───────────────────────── R9 · lineal vs no lineal ─────────────────────────
page('Lineal o no lineal',
 'Si solo miran las medias, la diferencia es minima. Pero la caja de los no lineales es enorme: contiene a la vez los dos mejores metodos del estudio y los dos peores.',
 f'''<h1>¿Lineal o no lineal?</h1>
 <div class="sub">La pregunta que traía desde el primer avance. La respuesta es que la pregunta está mal planteada.</div>
 <div class="row">
   <div class="fig"><img src="{img('lin_vs_nolin')}"></div>
   <div class="side">
     <div class="big">Lineal <span class="blu">0,179</span> &nbsp;·&nbsp; No lineal <span class="blu">0,203</span></div>
     <div class="sub" style="margin-top:28px">En promedio, casi lo mismo.</div>
     <div class="big" style="margin-top:40px">Pero la categoría «no lineal» contiene
       <span class="hi">los dos mejores</span> métodos del estudio
       y <span class="bad">los dos peores</span>.</div>
     <div class="sub" style="margin-top:28px">El promedio esconde justo lo que importa.</div>
   </div>
 </div>''', 'tl')

# ───────────────────────── R10 · coste ─────────────────────────
page('Calidad contra coste',
 'Cuatro ordenes de magnitud entre el metodo mas barato y el mas caro. PCA saca la mitad del ARI de UMAP con casi cuatrocientas veces menos de computo.',
 f'''<h1>Calidad contra coste</h1>
 <div class="sub">Cuatro órdenes de magnitud entre el método más barato y el más caro.</div>
 <div class="row">
   <div class="fig"><img src="{img('calidad_costo')}"></div>
   <div class="side">
     <div class="card"><div class="k hi" style="font-size:48px">PCA</div>
       <div class="l">La mitad del ARI de UMAP<br>con unas 390 veces menos de cómputo</div></div>
     <div class="card" style="border-color:#5a3a3a"><div class="k bad" style="font-size:48px">MDS · 70 s</div>
       <div class="l">El método más caro del estudio<br>y el puesto 11 de 18 en calidad</div></div>
   </div>
 </div>''')

# ───────────────────────── R11 · hiperparametros ─────────────────────────
page('Sensibilidad a los hiperparametros',
 'Decir UMAP gana sin haber barrido sus parametros seria reportar un accidente de la configuracion por defecto. Y fijense en t-SNE: el mejor ARI esta en perplejidad quince y el mejor Silhouette en cincuenta. Otra vez divergen.',
 f'''<h1>¿Y si muevo los hiperparámetros?</h1>
 <div class="sub">Reportar que UMAP gana sin barrer sus parámetros sería reportar un accidente.</div>
 <div class="row">
   <div class="fig"><img src="{img('barrido_umap')}"></div>
   <div class="fig"><img src="{img('barrido_tsne')}"></div>
 </div>
 <div class="big" style="margin-top:26px">UMAP recorre de <span class="bad">0,343</span>
   a <span class="hi">0,538</span> según sus parámetros.
   En t&#8209;SNE el mejor ARI está en perplejidad 15 y el mejor Silhouette en 50:
   <span class="warn">las métricas vuelven a divergir</span>.</div>''', 'tl')

# ───────────────────────── R12 · validez del submuestreo ─────────────────────────
page('Es valido trabajar con 4000',
 'Esto no lo asumi, lo medi. Dos de las tres curvas ya se aplanaron. La de UMAP todavia crece, asi que sus cifras son una cota inferior: con el conjunto completo su ventaja seria mayor, no menor.',
 f'''<h1>¿Bastan 4 000 imágenes?</h1>
 <div class="sub">El submuestreo se mide, no se asume.</div>
 <div class="fig"><img src="{img('curva_submuestreo')}"></div>
 <div class="big" style="margin-top:20px">PCA <span class="hi">+1,6 %</span> ·
   Isomap <span class="hi">&minus;3,5 %</span> ya están estables.
   UMAP <span class="warn">+5,1 %</span> todavía crece:
   sus cifras son una <span class="warn">cota inferior</span>.</div>''')

# ───────────────────────── R13 · conviene reducir ─────────────────────────
page('Conviene reducir',
 'La pregunta mas practica de todas. Con la correccion de cobertura la respuesta es si, y es moderada. Fijense donde menos ayuda: en Olivetti, que es justo donde uno pensaria que reducir es mas necesario porque tiene cuatro mil dimensiones. Ahi el problema no es la dimension: son diez fotos por persona.',
 f'''<h1>Entonces, ¿me conviene reducir?</h1>
 <div class="sub">Mejor combinación por conjunto, solo con algoritmos de cobertura completa.</div>
 <table style="margin-top:44px">
   <tr><th>Conjunto</th><th>Mejor combinación</th><th>ARI</th><th>Sin reducir</th><th>Ganancia</th></tr>
   <tr><td>MNIST</td><td>t&#8209;SNE 2D + Bayesian GMM</td><td>0,562</td><td>0,376</td><td class="hi">+0,186</td></tr>
   <tr><td>Fashion&#8209;MNIST</td><td>UMAP 2D + MiniBatch K&#8209;Means</td><td>0,497</td><td>0,407</td><td class="hi">+0,090</td></tr>
   <tr><td>Olivetti</td><td>Factor Analysis 10D + Spectral</td><td>0,552</td><td>0,516</td><td class="warn">+0,036</td></tr>
 </table>
 <div class="big" style="margin-top:46px">Sí conviene, y <span class="warn">menos de lo que sugiere
   una lectura descuidada</span>.<br>
   <span style="font-size:33px;color:{TENUE}">Sin la corrección de cobertura habría reportado ganancias de más de treinta puntos.</span></div>''', 'tl')

# ───────────────────────── R14 · conclusiones ─────────────────────────
page('Conclusiones',
 'Cuatro conclusiones. La primera es la respuesta a la pregunta central del proyecto, y es una respuesta negativa: en el escenario realista, sin etiquetas, la evidencia que tiene el analista es enganosa.',
 f'''<h1>Cuatro conclusiones</h1>
 <ul>
   <li>Las métricas internas <span class="bad">sirven mal</span> para elegir un método de reducción.
       No son ruidosas: apuntan en sentido contrario.</li>
   <li>Lo que preserva la estructura es <span class="hi">preservar vecindades</span>,
       no la no linealidad.</li>
   <li>Reducir a dos dimensiones <span class="warn">mejora la apariencia y empeora el resultado</span>.</li>
   <li>Reducir ayuda entre +0,04 y +0,19 de ARI, y toda comparación con métodos de densidad
       debe reportar <span class="hi">cobertura</span>.</li>
 </ul>
 <div class="big" style="margin-top:30px">En la práctica: UMAP o t&#8209;SNE hacia
   <span class="hi">diez</span> dimensiones, no hacia dos, y después K&#8209;Means, GMM o espectral.</div>''')

# ───────────────────────── R15 · reproducibilidad ─────────────────────────
page('Reproducible',
 'Cierro con lo que para mi es el cierre correcto de un trabajo asi. Todo esta publicado, y el README trae las cifras de control para que cualquiera verifique que su reproduccion salio bien.',
 f'''<h1>Todo esto es verificable</h1>
 <div class="sub">Repositorio público con el notebook, los once CSV, las figuras y el artículo.</div>
 <div class="card" style="margin-top:44px;border-color:#2f5a4a">
   <div style="font-family:monospace;font-size:36px;color:{VERDE}">
     github.com/davidgil9302/dimensionality-reduction-clustering</div>
 </div>
 <div class="sub" style="margin-top:36px">El README trae las cifras de control.
   Si a alguien le salen estos tres números, reprodujo el experimento:</div>
 <div class="nums" style="margin-top:34px">
   <div class="num"><div class="n">1 620</div><div class="c">filas</div></div>
   <div class="num"><div class="n">1 433</div><div class="c">válidas</div></div>
   <div class="num"><div class="n" style="color:{VERDE}">0</div><div class="c">fallos</div></div>
 </div>
 <div class="sub" style="margin-top:34px">Semilla 77 y versiones exactas registradas en
   <span style="font-family:monospace">entorno.json</span>.</div>''', 'tl')

# ───────────────────────── ensamblar ─────────────────────────
html = ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
        f'<style>{CSS}</style></head><body>' + ''.join(P) + '</body></html>')
open('resultados.html', 'w', encoding='utf-8').write(html)
print('paginas:', len(P), '| tamano:', round(len(html.encode())/1024/1024, 2), 'MB')
