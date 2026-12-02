# Notas para presentar · Meta producto

Para tener a la mano al explicar la página de gráficas. No van en la página.

## ¿Por qué proyectar Q4?

Q4 todavía no termina, y comparar 2 meses contra 3 hace que todo se vea más bajo. La proyección (recuadros punteados en Q4) completa el trimestre con un supuesto simple: **diciembre igual al promedio de octubre y noviembre** (promedio × 3).

- **El costo por SQL no cambia** con la proyección: inversión y SQL crecen igual.
- **Es un escenario optimista:** diciembre suele bajar por vacaciones y la segunda mitad de noviembre ya cayó (44 registros del 1 al 18 contra 5 del 19 al 30).
- **Sirve para comparar con Q3**, no como meta ni pronóstico.

## ¿Por qué en Q1 hay 72 registros y 73 contactos reales?

Meta y HubSpot cuentan con reglas distintas: Meta solo cuenta un registro si la persona se registra dentro de los 7 días después de dar clic, y HubSpot le da el contacto a Meta si su primera visita vino de un anuncio, aunque se haya registrado semanas después o por otro formulario. Por eso en Q1 las cifras casi coinciden (72 y 73), pero no son exactamente las mismas personas.

## ¿Por qué el mismo resultado se cuenta en más de un canal?

**En HubSpot (Anuncios → Atribución), noviembre, solo Meta:**
- «Todas las interacciones con anuncios» → **117 contactos** para Meta: cuenta a cualquiera que tocó un anuncio de Meta en algún momento, aunque llegara primero por Google.
- «Primera interacción con anuncio» → **96 contactos**: solo si su primer contacto con Lapzo fue un anuncio de Meta.
- Los 21 de diferencia llegaron primero por otro canal y después tocaron un anuncio de Meta.

**Ejemplo:** Ana busca en Google y entra al sitio; días después da clic en un anuncio de Meta, se registra y pasa a SQL.
- Con «todas las interacciones», el SQL cuenta para Google **y** para Meta (2 veces).
- Con «primera interacción», solo para Google (1 vez).

**La relación con la configuración de Meta:** en Meta pasa algo parecido, pero dentro de Meta. La «Attribution setting» de cada campaña (por ejemplo «7-day click, 1-day engagement, 1-day view» en TaaS) decide qué registros se anota Meta:
- «1-day view» = Meta se anota el registro aunque la persona **solo haya visto** el anuncio y después llegara por Google.
- Por eso Meta y Google pueden los dos contar el mismo registro como suyo.

**Solución:** una sola regla para todos los canales, «primera interacción» (fuente original). En HubSpot, comparar canales con esa vista; en el reporte por canal, cada SQL en un solo canal; en Meta, quitar «1-day view» de TaaS para que todas las campañas cuenten igual.

## «Mejoró la calidad, no el precio»

- Costo por contacto real casi igual todo el año: Q1 $1,511 · Q2 $1,365 · Q3 $1,355 · Q4 $1,581.
- % de contactos que llega a SQL: Q1 1% · Q2 1% · Q3 6% · Q4 17%.
- Costo por SQL = costo por contacto ÷ % que llega a SQL → Q1 $1,511 ÷ 1.4% ≈ $110,304; Q4 $1,581 ÷ 17% ≈ $9,289 (−92%).
- Ejemplo: el anzuelo cuesta lo mismo, pero ahora sacas peces que sí sirven.
- La mejora llegó **con las fugas todavía abiertas** (exclusiones mal armadas, sin aviso de SQL a Meta, conjuntos que no aprenden, TaaS sin demos). Corregirlas debería subir más la calidad.
- No se puede asegurar la causa: coincide con AI Course Builder y TaaS (fin de octubre), cambios de audiencias en P1 y quizá mejor seguimiento de Ventas. Números chicos (1, 1, 5 y 8 SQL).
