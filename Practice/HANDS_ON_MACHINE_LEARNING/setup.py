import sys 

assert sys.version_info >= (3, 7)


#Scikit-Learn verification 

from packaging import version 

import sklearn 

assert version.parse(sklearn.__version__) >= version.parse("1.0.1")

print("Environment checks passed!")
print("Python: ", sys.version)
print("Scikit-Learn: ", sklearn.__version__)



