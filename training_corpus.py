class TrainingCorpus:
    FILE_PATH = "palabras.txt"

    @staticmethod
    def get_default_text():
        try:
            with open(TrainingCorpus.FILE_PATH, "r", encoding="utf-8") as f:
                text = f.read()
                return text if text else ""
        except FileNotFoundError:

            return """


                    Palabras comunes lales : tablet fumar cafe solo sacarina mary llamar hermana whatsapp mensaje alberto anton cuidadora baño 

                    soy lales tal 
                    hola como estas estoy bien gracias
                    quiero puedo necesito tengo hacer favor
                    buenos dias tardes noches
                    fumar cafe solo sacarina mary hermana whatsapp mensaje estoy quiero dinero tarjeta cargador tablet cuidador cuidadora llamar silla funciona dientes boca duele 
                    de la que el en y a los del se las por un para con no una su al lo como más pero sus le ya o este sí porque esta entre cuando muy sin sobre también me hasta hay donde quien desde todo nos durante todos uno les ni contra otros ese eso ante ellos e esto mí antes algunos qué unos yo otro otras otra él tanto esa estos mucho quienes nada muchos cual poco ella estar estas algunas algo nosotros mi mis tú te ti tu tus ellas nosotras vosotros vosotras os mío mía míos mías tuyo tuya tuyos tuyas suyo suya suyos suyas
                    hacer tener poder decir ir ver dar saber querer llegar pasar deber poner parecer quedar creer hablar llevar dejar seguir encontrar llamar venir pensar salir volver tomar conocer vivir sentir tratar mirar existir entrar trabajar escribir perder producir ocurrir entender pedir recibir recordar terminar permitir aparecer conseguir comenzar servir sacar necesitar mantener resultar suponer lograr explicar preguntar estudiar intentar lograr comenzar ayudar mostrar escuchar correr jugar abrir cambiar continuar crear leer crecer perder sentir vivir morir empezar acabar cumplir traer esperar gustar
                    hola como estas bien gracias bueno mal hoy ayer mañana siempre nunca aquí allí ahora luego antes después pronto tarde temprano rápido lento fácil difícil grande pequeño nuevo viejo mejor peor mucho poco bastante demasiado menos más menos algo nada alguien nadie todo cada cual cualquiera mismo misma mismos mismas otro otra otros otras
                    casa trabajo persona gente día año tiempo lugar mundo país ciudad vida mano parte forma caso punto problema ejemplo sistema historia agua aire fuego tierra luz noche día semana mes año familia amigo amiga amor
                    yo tú él ella nosotros vosotros ellos esto eso aquello aquí ahí allí ahora antes después siempre nunca hoy mañana ayer pronto tarde bien mal así también tampoco sí no ya aún ser estar tener hacer decir poder ir ver dar saber querer llegar pasar deber poner parecer quedar creer hablar llevar dejar seguir encontrar llamar venir pensar salir volver tomar conocer vivir sentir tratar mirar contar empezar esperar buscar existir entrar trabajar escribir perder producir ocurrir entender pedir recibir recordar terminar permitir aparecer conseguir comenzar servir sacar necesitar mantener resultar leer caer 
                    cambiar presentar crear abrir considerar oír acabar convertir ganar formar traer partir morir aceptar realizar suponer comprender lograr explicar preguntar tocar reconocer estudiar alcanzar nacer dirigir correr utilizar pagar ayudar gustar jugar escuchar cumplir ofrecer descubrir levantar intentar usar decidir repetir olvidar mostrar enseñar responder cortar cerrar caminar cuidar romper aprender añadir sufrir subir bajar enviar compartir comprar vender viajar dormir comer beber cocinar limpiar construir destruir amar odiar reír llorar pensar imaginar crear crecer disminuir aumentar cambiar seguir 
                    parar empezar terminar casa perro gato persona gente hombre mujer niño niña amigo amiga familia trabajo escuela ciudad país mundo día noche tiempo año cosa problema mano parte lugar caso semana empresa sistema programa pregunta gobierno número grupo hecho vida punto forma agua luz historia poder servicio área nombre presidente equipo minuto idea cuerpo información nada razón ejemplo situación proceso mercado producto tecnología sociedad actividad organización desarrollo resultado cambio atención decisión energía educación salud seguridad cultura nivel efecto control objetivo valor relación economía 
                    política comunidad necesidad calidad acción modelo espacio proyecto ley precio plan tipo función conocimiento medio momento servicio apoyo red producción investigación realidad sentido dirección estrategia condición experiencia práctica oportunidad crecimiento impacto comunicación recurso estructura diseño operación comportamiento tendencia material método objetivo variable función contexto medida resultado análisis sistema proceso mejora innovación liderazgo rendimiento capacidad habilidad competencia cooperación integración transformación optimización evaluación implementación ejecución seguimiento 
                    control ajuste planificación organización coordinación supervisión dirección gestión desarrollo expansión reducción incremento estabilidad eficiencia productividad rendimiento calidad consistencia fiabilidad seguridad protección acceso disponibilidad escalabilidad flexibilidad adaptabilidad compatibilidad integración interoperabilidad mantenimiento soporte actualización mejora continua automatización digitalización transformación innovación creatividad estrategia táctica objetivo misión visión valor propósito impacto resultado éxito fracaso aprendizaje error corrección iteración mejora progreso avance 
                    retroceso análisis síntesis evaluación revisión validación verificación prueba experimento modelo simulación implementación despliegue operación monitoreo optimización ajuste calibración configuración personalización adaptación integración conexión enlace relación dependencia interacción comunicación transferencia transmisión recepción almacenamiento procesamiento cálculo análisis interpretación decisión acción reacción respuesta comportamiento patrón tendencia variación cambio estabilidad equilibrio sistema entorno contexto escenario situación condición estado transición evolución desarrollo crecimiento 
                    expansión contracción reducción incremento mejora deterioro eficiencia eficacia productividad rendimiento calidad precisión exactitud consistencia confiabilidad seguridad riesgo amenaza vulnerabilidad protección prevención mitigación respuesta recuperación resiliencia adaptación transformación innovación cambio mejora evolución progreso avance desarrollo crecimiento expansión
                        
                    
                    
                    """

    @staticmethod
    def add_text_if_new(word):
        word = word.strip().lower()

        if not word:
            return

        try:
            with open(TrainingCorpus.FILE_PATH, "r", encoding="utf-8") as f:
                existing_words = set(f.read().split())
        except FileNotFoundError:
            existing_words = set()

        if word not in existing_words:
            with open(TrainingCorpus.FILE_PATH, "a", encoding="utf-8") as f:
                f.write(word + "\n")