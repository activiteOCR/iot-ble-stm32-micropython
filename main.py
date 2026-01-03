# Cet exemple montre comment programmer un périphérique BLE avec la norme Blue-ST pour 
# envoyer des mesures de température et contrôler une LED en utilisant un service 
# contenant une caractéristique de température.
# La température est mesurée par un capteur de température I2C BME280 toutes 
# les cinq secondes et notifiée à la même fréquence à un éventuel central BLE.
# Si vous n'avez pas de capteur BME280, il suffit de préciser SENSOR = False 
# pour simuler les mesures de température avec un générateur de nombres aléatoires.

import ble_sensor # Implémentation du BLE GATT selon Blue-ST
import bluetooth # Pour la gestion du BLE
from time import sleep_ms # Pour la gestion des temporisations

# Est-ce qu'un module I2C capteur de température BME280 est connecté à la NUCLEO-WB55 ?
SENSOR = False

# Si vous ne disposez pas d'un capteur de température
if not SENSOR:

	print("Aucun capteur BME280, les mesures seront simulées")
	from random import randint

# Si vous disposez d'un capteur de température
else:

	print("Mesures avec le capteur BME280")
	from machine import I2C # Pilote du contrôleur de bus I2C
	import bme280 # Pilote du capteur

	# On utilise l'I2C n°1 de la carte NUCLEO-WB55 pour communiquer avec le capteur
	i2c = I2C(1)

	# Pause d'une seconde pour laisser à l'I2C le temps de s'initialiser
	sleep_ms(1000)

	# Liste des adresses I2C des périphériques présents
	print("List of I2C addresses: " + str(i2c.scan()))

	# Instanciation du capteur
	bme = bme280.BME280(i2c=i2c)

# Instantiation du BLE
ble = bluetooth.BLE()
ble_device = ble_sensor.BLESensor(ble)

while True:

	if not SENSOR:
		# Valeur aléatoire entre -20 et 90 °C
		temperature = randint(-20, 90)
	else:
		# Lecture des valeurs mesurées par le BME280
		bme280 = bme.values
		temperature = round(bme280[0],1)
	
	print("Température: " + str(temperature) + "°C")
	
	# Envoi en BLE de la température en choisissant de notifier l'application
	ble_device.set_data_temperature(temperature, notify=1) 
	
	# Temporisation de cinq secondes
	sleep_ms(5000)
