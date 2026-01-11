import PIL.Image
ASCII_CHARS = ["@","#","$","%","?","*","+",";",":",",","."]

def mudarTamanho(image, nova_largura = 100):
    width, height = image.size
    razao = height / width
    nova_altura = int(nova_largura * razao)
    imagem_remodelada = image.resize((nova_largura, nova_altura))
    return (imagem_remodelada)

def deixarCinza(image):
    imagem_cinza = image.convert("L")
    return(imagem_cinza)

def pixel_to_ascii(image):
    pixels = image.getdata()
    caracteres = "".join([ASCII_CHARS[pixel//25] for pixel in pixels])
    return(caracteres)

def main(nova_largura = 100):
    #permite que o usuario insira a imagem
    path = input("Insira o caminho aonde a imagem está guardada: \n")
    try:
        image = PIL.Image.open(path)
    except:
        print(path, "não é um caminho valido.")

    nova_imagem = pixel_to_ascii(deixarCinza(mudarTamanho(image)))
    
    conta_pixel = len(nova_imagem)
    ascii_imagem = "\n".join(nova_imagem[i:(i+nova_largura)] for i in range(0, conta_pixel, nova_largura))

    print(ascii_imagem)

    with open("ascii_imagem.txt","w") as f:
        f.write(ascii_imagem)
        
main()