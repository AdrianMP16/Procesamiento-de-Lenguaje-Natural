from flask import Flask, render_template, request, jsonify
import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.stem import SnowballStemmer
import spacy

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')
nlp = spacy.load("es_core_news_sm")

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/procesar', methods=['POST'])
def procesar():
    data = request.json
    texto = data.get('texto', '')
    accion = data.get('accion')
    
    if accion == 'tokenizar':
        textolow = texto.lower()
        resultado = word_tokenize(textolow)
    elif accion == 'normalizacion':
        tokens = word_tokenize(texto)
        resultado = []
        for t in tokens:
            if t.isupper() and t in siglas_conocidas:
                resultado.append(siglas_conocidas[t])
            elif t.isalnum():
                resultado.append(t.lower())
        resultado = " ".join(resultado)
    elif accion == 'lematizacion':
        doc = nlp(texto)
        resultado = [token.lemma_ for token in doc if not token.is_punct]
    elif accion == 'stemming':
        stemmer = SnowballStemmer('spanish')
        tokens = word_tokenize(texto)
        resultado = [stemmer.stem(t) for t in tokens]
    else:
        resultado = []
        
    return jsonify({'resultado': str(resultado)})

siglas_conocidas = {
    "ONU": "Organización de las Naciones Unidas", "OMS": "Organización Mundial de la Salud",
    "UNESCO": "Organización de las Naciones Unidas para la Educación, la Ciencia y la Cultura",
    "OTAN": "Organización del Tratado del Atlántico Norte", "UE": "Unión Europea",
    "ONG": "Organización No Gubernamental", "FMI": "Fondo Monetario Internacional",
    "PIB": "Producto Interno Bruto", "IVA": "Impuesto al Valor Agregado",
    "DNI": "Documento Nacional de Identidad", "FBI": "Federal Bureau of Investigation",
    "NASA": "National Aeronautics and Space Administration", "RAE": "Real Academia Española",
    "FIFA": "Fédération Internationale de Football Association", "ONG": "Organización No Gubernamental",
    "ADN": "Ácido Desoxirribonucleico", "SIDA": "Síndrome de Inmunodeficiencia Adquirida",
    "TIC": "Tecnologías de la Información y Comunicación", "USB": "Universal Serial Bus",
    "PDF": "Portable Document Format", "HTML": "HyperText Markup Language",
    "CEO": "Chief Executive Officer", "IA": "Inteligencia Artificial",
    "ONG": "Organización No Gubernamental", "CPU": "Central Processing Unit",
    "RAM": "Random Access Memory", "GPS": "Global Positioning System",
    "ONG": "Organización No Gubernamental", "OEA": "Organización de los Estados Americanos",
    "BID": "Banco Interamericano de Desarrollo", "OMS": "Organización Mundial de la Salud",
    "EPN":"Escuela Politecnica Nacional"
}

if __name__ == '__main__':
    app.run(debug=True)