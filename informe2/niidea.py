'''
Crear una red bayesiana desde un fichero bif
'''
from pgmpy.readwrite import BIFReader
#from pgmpy.readwrite import BIFWriter
from pgmpy.inference import VariableElimination
reader = BIFReader("cancer.bif")
model = reader.get_model()
# Acceder a los elementos del modelo
var = model.nodes()
edges = model.edges()
cpds = model.get_cpds()
print(f"Variables en el modelo: {var} \n")
print(f"Aristas en el modelo: {edges} \n")
print(f"CPDs en el modelo:")
for cpd in cpds:
    print(cpd)
# Imprimir el modelo en fichero bif
model.save('cancerW',filetype='bif')
# Inferencia por eliminación de variables
model_infer = VariableElimination(model)
# Calcular la probabilidad de Cancer dado Fumador = verdad
q = model_infer.query(variables=['Cancer'], evidence={'Fumador':'verdad'})
print("\n\nProbabilidad de Cancer dado Fumador = Verdad\n\n",q)