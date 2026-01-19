from flask import Flask, render_template, request, redirect
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')


app = Flask(__name__)

# Rutas para pagina Inicio (index)
@app.route('/')

def formulario(): 
    
    try:
        df=pd.read_csv('datoEncuesta.csv') #Leer el archivo
        
        #Gráfica de torta
        fig1, ax1=plt.subplots()
        seconta=df['financiamiento'].value_counts()
        ax1.pie(seconta, labels=seconta.index, autopct='%1.1f%%')
        ax1.axis('equal')
        plt.savefig('static/graficoTorta.png')
        plt.close(fig1)
        
    except FileNotFoundError:
        pass
    
    return render_template('index.html')

def submit_form():

    financiamiento=request.form['financiamiento']
    
    #Crear un diccionario
    nuevo_dato={
        
        'financiamiento':[financiamiento]
    }

    df_nuevo=pd.DataFrame(nuevo_dato)

    #Guardar datos en un archivo CSV
    try:

        df_existente=pd.read_csv('datoEncuesta.csv')
        df_total=pd.concat([df_existente, df_nuevo])
        df_total.to_csv('datoEncuesta.csv', index=False)

    except FileNotFoundError:
        df_nuevo.to_csv('datoEncuesta.csv', index=False)    

    return redirect('/')

@app.route('/submit', methods=['POST'])

def index():
    return render_template('index.html')



@app.route('/conocenos')
def conocenos():
    
    df = pd.read_csv("datosTorta.csv")
       
    fig1, ax2 = plt.subplots()
    ax2.bar(df['Edad'], df['Porcentaje'], color='OliveDrab')
    ax2.set_xlabel('Edad')
    ax2.set_ylabel('Porcentaje')
    plt.savefig('static/edades.png')
    plt.close(fig1)
   
    return render_template('conocenos.html')

@app.route('/cursos')
def cursos():
    x = [2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018]
    y= [10.4, 11.6, 14.1, 12.6, 12.2, 7.5, 6.7, 5.9, 4.9, 5.2, 8.9, 8.7, 6.5]

    plt.fill_between(x, y, color="coral", alpha=0.5, label='y1')
    
    #Etiquetas y titulos
    plt.title('Gráfico de área entre dos curvas')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()
    plt.savefig('static/graficoArea.png')
    plt.close()
    
    return render_template('cursos.html')

@app.route('/emprendedores')
def emprendedores():
    return render_template('emprendedores.html')

@app.route('/contacto')
def contacto():
    return render_template('contacto.html')
   

@app.route('/submit', methods=['POST'])

def submit_form():

    nombre=request.form['nombre']
    apellido=request.form['apellido']
    genero=request.form['genero']
    telefono=request.form['telefono']
    correo=request.form['correo']
    lista=request.form['lista']
    mensaje=request.form['mensaje']

    #Crear un diccionario

    nuevo_dato={

        'Nombre':[nombre],
        'apellido':[apellido],
        'genero':[genero],
        'telefono':[telefono],
        'correo':[correo],
        'lista':[lista],
        'mensaje':[mensaje]   
    }

    df_nuevo=pd.DataFrame(nuevo_dato)

    #Guardar datos en un archivo CSV

    try:
        df_existente=pd.read_csv('data.csv')
        df_total=pd.concat([df_existente, df_nuevo])
        df_total.to_csv('data.csv', index=False)

    except FileNotFoundError:
        df_nuevo.to_csv('data.csv', index=False)    

    return redirect('contacto.html')



""" 
#Ruta pagina Conocenos

@app.route('/conocenos')
def conocenos():
    df = pd.read_csv("datosTorta.csv")
       
    fig1, ax2 = plt.subplots()
    ax2.bar(df['Edad'], df['Porcentaje'], color='OliveDrab')
    ax2.set_xlabel('Edad')
    ax2.set_ylabel('Porcentaje')
    plt.savefig('static/edades.png')
    plt.close(fig1)

    return render_template('/conocenos')"""

#Ruta pagina contacto

"""
@app.route('/contacto', )

def contacto():
    return render_template('/contacto')

def formulario():

    return render_template('/contacto')

@app.route('/submit', methods=['POST'])

def submit_form():

    nombre=request.form['nombre']
    apellido=request.form['apellido']
    genero=request.form['genero']
    telefono=request.form['telefono']
    correo=request.form['correo']
    lista=request.form['lista']
    mensaje=request.form['mensaje']

    #Crear un diccionario

    nuevo_dato={

        'Nombre':[nombre],
        'apellido':[apellido],
        'genero':[genero],
        'telefono':[telefono],
        'correo':[correo],
        'lista':[lista],
        'mensaje':[mensaje]   
    }

    df_nuevo=pd.DataFrame(nuevo_dato)

    #Guardar datos en un archivo CSV

    try:
        df_existente=pd.read_csv('data.csv')
        df_total=pd.concat([df_existente, df_nuevo])
        df_total.to_csv('data.csv', index=False)

    except FileNotFoundError:
        df_nuevo.to_csv('data.csv', index=False)    

    return redirect('/') """


# Ejecutar la aplicación

if __name__ =="__main__":
    app.run(debug=True)