from obd import obd
connection = obd.OBD()
cmd = obd.commands.RPM
response = connection.query(cmd)
print(response.value)