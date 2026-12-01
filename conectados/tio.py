
import random
import unicodedata

nombre = "TITO"

def normalizar(texto):
    texto = texto.lower().strip()
    texto = unicodedata.normalize('NFD', texto)
    return ''.join(c for c in texto if unicodedata.category(c) != 'Mn')


respuestas = [
    "No estoy seguro de esa respuesta. Podes preguntarme sobre transferencias o seguridad digital.",
    "¡No te preocupes! Intenta preguntarme de otra manera.",
    "No tengo esa informacion todavia. Si se trata de una operacion bancaria, consulta con tu banco.",
    "¿Podes explicarme un poco mejor? Quiero ayudarte.",
    "Recorda que es importante realizar todas las operaciones con tranquilidad y sin apuro."
]


def estado_inicial():
    return {
        "ultima_consulta": ""
    }



def responder(mensaje, estado):

    pregunta = normalizar(mensaje)

    anterior = estado.get("ultima_consulta", "")

    estado["ultima_consulta"] = pregunta



    if "hola" in pregunta or "buenas" in pregunta:
        return "¡Hola! Soy TITO. Estoy aqui para ayudarte con la tecnologia.", estado

    elif "como estas" in pregunta:
        return "¡Muy bien! Preparado para responder tus consultas.", estado

    elif "quien sos" in pregunta or "quien eres" in pregunta:
        return "Soy TITO, tu asistente de tecnologia y seguridad digital.", estado


    elif "transferencia" in pregunta or "transferir" in pregunta:
        return "Una transferencia permite enviar dinero desde una cuenta bancaria o billetera virtual hacia otra persona. Antes de confirmar, revisa siempre los datos del destinatario.", estado


    elif "billetera virtual" in pregunta:
        return "Una billetera virtual es una aplicacion que permite guardar dinero digitalmente, realizar pagos, enviar dinero y consultar movimientos.", estado

    elif "mercado pago" in pregunta:
        return "Mercado Pago es una billetera virtual que permite realizar pagos, transferencias y otras operaciones desde el celular.", estado


    elif "qr" in pregunta:
        return "Un codigo QR permite realizar pagos escaneando una imagen desde una aplicacion. Recorda revisar el importe y el destinatario antes de confirmar.", estado


    elif "comprobante" in pregunta or "pague" in pregunta:
        return "Podes revisar los movimientos de tu cuenta y buscar el comprobante de la operacion. No te guies solamente por una captura de pantalla que te envie otra persona.", estado



    elif "me estafaron" in pregunta or "estafa" in pregunta or "estafas" in pregunta:
        return "Las estafas digitales son engaños que buscan obtener dinero o informacion personal. Si sospechas de una estafa, no compartas datos y contacta a tu banco por sus canales oficiales.", estado

    elif "llamada" in pregunta or "me llamaron del banco" in pregunta:
        return "Si alguien te llama diciendo que trabaja para el banco, no compartas contraseñas ni codigos. Corta la comunicacion y contacta al banco por sus canales oficiales.", estado

    elif "mensaje" in pregunta or "enlace" in pregunta or "link" in pregunta:
        return "No abras enlaces desconocidos. Algunos mensajes falsos imitan a bancos y empresas para robar informacion.", estado


    elif "contrasena" in pregunta or "clave" in pregunta:
        return "Nunca compartas tus contraseñas. Los bancos no necesitan que les informes tus claves personales.", estado

    elif "codigo" in pregunta:
        return "Nunca compartas codigos de verificacion que recibas por mensaje. Pueden permitir que otra persona acceda a tus cuentas.", estado

    elif "datos personales" in pregunta:
        return "Protege tu DNI, datos bancarios, contraseñas y codigos de seguridad. Compartilos solamente cuando sea necesario y mediante canales seguros.", estado


    elif "perdi el celular" in pregunta or "me robaron el celular" in pregunta:
        return "Comunicate cuanto antes con tu banco para proteger tus cuentas y bloquear los accesos necesarios. Tambien contacta a tu compania telefonica.", estado

    elif "me equivoque" in pregunta or "transferi mal" in pregunta:
        return "Comunicate inmediatamente con tu banco por un canal oficial y explica lo sucedido. No realices nuevos pagos para intentar solucionar el problema.", estado

    elif "que hago si me estafaron" in pregunta:
        return "Contacta inmediatamente a tu banco, informa lo sucedido y solicita ayuda para proteger tu cuenta. Guarda los mensajes y comprobantes y realiza la denuncia correspondiente.", estado

 
    elif "seguridad" in pregunta or "proteger" in pregunta:
        return "Para navegar seguro utiliza contraseñas personales, evita enlaces desconocidos y nunca compartas tus codigos de seguridad.", estado


    elif "que hablamos antes" in pregunta:
        if anterior:
            return "Tu consulta anterior fue: " + anterior, estado
        else:
            return "Todavia no hemos hablado. ¿Que te gustaria saber?", estado

    elif "gracias" in pregunta:
        return "¡De nada! Me alegra poder ayudarte. Recorda que siempre podes consultar tus dudas.", estado

    elif "salir" in pregunta or "chau" in pregunta or "adios" in pregunta:
        return "¡Hasta luego! Recorda navegar siempre con cuidado.", estado



    else:
        return random.choice(respuestas), estado


if __name__ == '__main__':

    estado = estado_inicial()

    print(responder("hola", estado)[0])
    print(responder("que es una transferencia", estado)[0])
    print(responder("que es un codigo QR", estado)[0])
