#!/bin/bash

python apuestas-service.py 500 &
python billetera-service.py 500 &
python resultados-service.py 500 &
python verificacion-service.py 500 &

wait

echo "Todos los generadores terminaron"
