import qrcode
from PIL import Image, ImageDraw, ImageFont

def generar_qr_con_texto_a4(texto_qr, texto_adicional, nombre_archivo="salida_a4.png", texto_qr2=None, texto_adicional2=None):
    """
    Genera una imagen A4 con uno o dos códigos QR y texto.
    
    Args:
        texto_qr: El texto/URL que se codificará en el primer QR
        texto_adicional: Texto que se mostrará debajo del primer QR
        nombre_archivo: Nombre del archivo de salida
        texto_qr2: (Opcional) El texto/URL para el segundo QR de WhatsApp
        texto_adicional2: (Opcional) Texto que se mostrará debajo del segundo QR
    """
    
    # Tamaño A4 en píxeles a 300 DPI (bueno para impresión)
    # A4 = 210mm x 297mm -> a 300 DPI = 2480 x 3508 píxeles
    ancho_a4 = 2480
    alto_a4 = 3508
    
    # Crear imagen A4 en blanco
    imagen_a4 = Image.new('RGB', (ancho_a4, alto_a4), 'white')
    draw = ImageDraw.Draw(imagen_a4)
    
    # 1. Generar el código QR
    qr = qrcode.QRCode(
        version=1,  # Tamaño del QR (1 es el más pequeño, aumenta si necesitás más datos)
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # Alta corrección de errores
        box_size=10,  # Tamaño de cada "caja" del QR
        border=4,  # Borde alrededor del QR
    )
    
    qr.add_data(texto_qr)
    qr.make(fit=True)
    
    # Crear imagen del QR
    img_qr = qr.make_image(fill_color="black", back_color="white")
    
    # 2. Redimensionar el QR para que se vea bien en A4
    # Lo hacemos de 1000x1000 píxeles (ajustá según necesites)
    tamaño_qr = 1000
    img_qr = img_qr.resize((tamaño_qr, tamaño_qr))
    
    # 3. Calcular posición para centrar el QR horizontalmente
    # y ponerlo en el tercio superior de la hoja
    pos_x = (ancho_a4 - tamaño_qr) // 2
    pos_y = 600  # Margen superior (aumentado para dejar espacio al texto de arriba)
    
    # 4. Agregar texto ARRIBA del primer QR
    try:
        # Intentar usar una fuente del sistema (ajustá la ruta si es necesario)
        fuente_grande = ImageFont.truetype("arial.ttf", 80)
        fuente_pequeña = ImageFont.truetype("arial.ttf", 50)
    except:
        # Si no encuentra la fuente, usa la predeterminada
        fuente_grande = ImageFont.load_default()
        fuente_pequeña = ImageFont.load_default()
    
    # Posición del texto (ARRIBA del QR)
    texto_y = pos_y - 150
    
    # Dibujar el texto centrado (arriba del QR)
    bbox = draw.textbbox((0, 0), texto_adicional, font=fuente_grande)
    ancho_texto = bbox[2] - bbox[0]
    texto_x = (ancho_a4 - ancho_texto) // 2
    
    draw.text((texto_x, texto_y), texto_adicional, fill='black', font=fuente_grande)
    
    # 5. Pegar el QR en la imagen A4
    imagen_a4.paste(img_qr, (pos_x, pos_y))
    
    # 5. Generar el segundo QR (WhatsApp) si se proporciona
    if texto_qr2 and texto_adicional2:
        # Generar el código QR de WhatsApp
        qr2 = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        
        qr2.add_data(texto_qr2)
        qr2.make(fit=True)
        
        # Crear imagen del segundo QR
        img_qr2 = qr2.make_image(fill_color="black", back_color="white")
        
        # Redimensionar el segundo QR
        img_qr2 = img_qr2.resize((tamaño_qr, tamaño_qr))
        
        # Calcular posición del segundo QR (debajo del primer QR)
        # El primer QR está en pos_y y tiene tamaño tamaño_qr
        # El segundo QR debe estar debajo del primero
        pos_y_qr2 = pos_y + tamaño_qr + 300  # Margen entre QR (espacio para texto + QR)
        
        # Agregar texto ARRIBA del segundo QR
        texto_y2 = pos_y_qr2 - 150
        
        bbox2 = draw.textbbox((0, 0), texto_adicional2, font=fuente_grande)
        ancho_texto2 = bbox2[2] - bbox2[0]
        texto_x2 = (ancho_a4 - ancho_texto2) // 2
        
        draw.text((texto_x2, texto_y2), texto_adicional2, fill='black', font=fuente_grande)
        
        # Pegar el segundo QR en la imagen A4
        imagen_a4.paste(img_qr2, (pos_x, pos_y_qr2))
    
    # 6. Agregar texto de colaboraciones en la parte inferior de la hoja
    texto_colaboraciones = "Colaboraciones en Mercado Pago al alias BACHATAAMATMP"
    
    # Posición del texto de colaboraciones (parte inferior de la hoja)
    texto_colab_y = alto_a4 - 200
    
    bbox_colab = draw.textbbox((0, 0), texto_colaboraciones, font=fuente_pequeña)
    ancho_colab = bbox_colab[2] - bbox_colab[0]
    texto_colab_x = (ancho_a4 - ancho_colab) // 2
    
    draw.text((texto_colab_x, texto_colab_y), texto_colaboraciones, fill='black', font=fuente_pequeña)
    
    # 7. Guardar la imagen
    imagen_a4.save(nombre_archivo, dpi=(300, 300))
    print(f"Imagen generada exitosamente: {nombre_archivo}")
    print(f"   Tamano: {ancho_a4}x{alto_a4} pixeles (A4 a 300 DPI)")



def generar_qr_con_texto_a4_solo_un_qr(texto_qr, texto_adicional1, nombre_archivo="salida_a4_solo_qr.png", texto_adicional2=None, tamaño_fuente=180, tipo_fuente="arial.ttf"):
    """
    Genera una imagen A4 con un único código QR que ocupa el mayor espacio posible.
    El texto aparece en la parte SUPERIOR con tamaño grande, y el QR debajo
    ocupando el máximo espacio restante.

    Args:
        texto_qr:         El texto/URL que se codificará en el QR
        texto_adicional1: Texto principal (línea 1) que se mostrará ARRIBA del QR
        nombre_archivo:   Nombre del archivo de salida (PNG)
        texto_adicional2: (Opcional) Segunda línea de texto, debajo de texto_adicional1
        tamaño_fuente:    (Opcional) Tamaño de la fuente en puntos (default: 180)
        tipo_fuente:      (Opcional) Nombre o ruta del archivo de fuente TTF (default: 'arial.ttf')
    """

    # Tamaño A4 en píxeles a 300 DPI
    # A4 = 210mm x 297mm -> a 300 DPI = 2480 x 3508 píxeles
    ancho_a4 = 2480
    alto_a4 = 3508

    # Márgenes
    margen = int(ancho_a4 * 0.04)  # ~99px a cada lado
    separador = 40  # espacio entre líneas de texto y entre texto y QR

    # Fuentes
    try:
        fuente1 = ImageFont.truetype(tipo_fuente, tamaño_fuente)
    except:
        fuente1 = ImageFont.load_default()

    # Medir alturas de texto en una imagen temporal
    imagen_tmp = Image.new('RGB', (ancho_a4, alto_a4), 'white')
    draw_tmp = ImageDraw.Draw(imagen_tmp)

    bbox1 = draw_tmp.textbbox((0, 0), texto_adicional1, font=fuente1)
    alto_texto1 = bbox1[3] - bbox1[1]

    alto_texto2 = 0
    if texto_adicional2:
        bbox2 = draw_tmp.textbbox((0, 0), texto_adicional2, font=fuente1)
        alto_texto2 = bbox2[3] - bbox2[1]

    # Calcular posiciones verticales
    pos_y_texto1 = margen
    pos_y_texto2 = pos_y_texto1 + alto_texto1 + separador if texto_adicional2 else None

    # El QR empieza debajo de todos los textos
    alto_bloque_texto = alto_texto1 + (separador + alto_texto2 if texto_adicional2 else 0)
    pos_y_qr = margen + alto_bloque_texto + separador

    # El QR ocupa el espacio restante (cuadrado)
    tamaño_qr_ancho = ancho_a4 - (margen * 2)
    tamaño_qr_alto  = alto_a4 - pos_y_qr - margen
    tamaño_qr = min(tamaño_qr_ancho, tamaño_qr_alto)

    # Crear la imagen A4 en blanco
    imagen_a4 = Image.new('RGB', (ancho_a4, alto_a4), 'white')
    draw = ImageDraw.Draw(imagen_a4)

    # 1. Dibujar texto_adicional1 centrado en la parte SUPERIOR
    ancho_t1 = bbox1[2] - bbox1[0]
    draw.text(((ancho_a4 - ancho_t1) // 2, pos_y_texto1), texto_adicional1, fill='black', font=fuente1)

    # 2. Dibujar texto_adicional2 (si existe) debajo del primero
    if texto_adicional2 and pos_y_texto2 is not None:
        bbox2r = draw.textbbox((0, 0), texto_adicional2, font=fuente1)
        ancho_t2 = bbox2r[2] - bbox2r[0]
        draw.text(((ancho_a4 - ancho_t2) // 2, pos_y_texto2), texto_adicional2, fill='black', font=fuente1)

    # 3. Generar el código QR
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(texto_qr)
    qr.make(fit=True)

    img_qr = qr.make_image(fill_color="black", back_color="white")
    img_qr = img_qr.resize((tamaño_qr, tamaño_qr))

    # 4. Centrar el QR horizontalmente y pegarlo debajo de los textos
    pos_x = (ancho_a4 - tamaño_qr) // 2
    imagen_a4.paste(img_qr, (pos_x, pos_y_qr))

    # 5. Guardar la imagen
    imagen_a4.save(nombre_archivo, dpi=(300, 300))
    print(f"Imagen generada exitosamente: {nombre_archivo}")
    print(f"   Tamaño QR: {tamaño_qr}x{tamaño_qr} píxeles")
    print(f"   Tamaño hoja: {ancho_a4}x{alto_a4} píxeles (A4 a 300 DPI)")



# Ejemplo de uso
if __name__ == "__main__":
    generar_qr_con_texto_a4(
        texto_qr="https://www.instagram.com/amatsocials_b?igsh=YjM5dmlrdXVkNTVk",
        texto_adicional="Instagram: @amatsocials_b",
        texto_qr2="https://chat.whatsapp.com/LMibaCwgAjz68SJfR21Oww",
        texto_adicional2="Grupo de whatsapp Anmat Social Bachata/Salsa",
        nombre_archivo="qr_amat_instagram_whatsapp_colaboraciones_a4.png"
    )
 
    generar_qr_con_texto_a4_solo_un_qr(
        texto_qr="https://www.instagram.com/amatsocials_b?igsh=YjM5dmlrdXVkNTVk",
        texto_adicional1="Instagram",
        texto_adicional2="@amatsocials_b",
        nombre_archivo="qr_amat_instagram_a4.png"
    )

    generar_qr_con_texto_a4_solo_un_qr(
        texto_qr="https://chat.whatsapp.com/LMibaCwgAjz68SJfR21Oww",
        texto_adicional1="Grupo de whatsapp",
        texto_adicional2="Anmat Social Bachata/Salsa",
        nombre_archivo="qr_amat_whatsapp_a4.png"
    )

    generar_qr_con_texto_a4_solo_un_qr(
        texto_qr="BACHATAAMATMP",
        texto_adicional1="Colaboraciones en Mercado Pago",
        texto_adicional2="Alias: BACHATAAMATMP",
        nombre_archivo="qr_amat_colaboraciones_a4.png",
        tamaño_fuente = 150
    )