import requests

base_url = "http://ip-api.com/json/"
ip = input("Enter IP Addresss: ")
a = requests.get(base_url + ip).json()




if a['status'] == 'success' :
    print(f"IP: {ip}")
    country, countryCode, region, regionName, city, zip, lat, lon, timezone , isp, org  = a['country'], a['countryCode'], a['region'], a['regionName'], a['city'], a['zip'], a['lat'], a['lon'], a["timezone"], a['isp'], a['org']
    print(f'Country: {country}\nCountry Code: {countryCode}\nRegion: {region}\nRegion Name: {regionName}\nCity: {city}\nZip :{zip}\nLatitude: {lat}\nLongitude: {lon}\nTimezone: {timezone}\nISP: {isp}\nOrganization: {org}')
    
else:
    print("something went wrong \n Maybe You entered a private arnge IP")

