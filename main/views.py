import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import ObHavoSerializer




url = 'https://jsonplaceholder.typicode.com/users'
class UserListAPIView(APIView):
    def get(self, request):
        try:
            respo = requests.get(url, timeout=10)
            respo.raise_for_status()

            data = respo.json()
            result = [
                {
                    'id': user['id'],
                    'full_name': user['name'],
                    'username': 
        user['username'],
                    'email': user['email'],
                    'city': user['address']
        ['city'],
                    'company': user['company']
        ['name'],
                }
                for user in data


            ]
            return Response(result, status=status.HTTP_200_OK)


        except requests.RequestException as exc:
                return Response(
                    {"error": str(exc)},
                status=status.HTTP_502_BAD_GATEWAY,
                )




    



class UserDetailAPIView(APIView):
    def get(self,request,id):
            urll = 'https://jsonplaceholder.typicode.com/users/1'
            try:
                respoo = requests.get(urll, timeout=10)
                respoo.raise_for_status()

                return Response( respoo.json())
            
            except requests.exceptions.HTTPError:
                if response.status_code == 404:
                    return Response(
                        {"error": "malumot topilmadi"},
        status=status.HTTP_404_NOT_FOUND
                
                        )

                    
                return Response(
                    {"error": "HTTP xatosi"},
                    status=response.status_code
                    )

            except requests.exceptions.RequestException as e:
                return Response(
                    {"error": str(e)},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                 )



class ObHavoAPIView(APIView):
    def get(self, request):
        latt = request.query_params.get('lat',"40.5272")
        lon = request.query_params.get('lon',"71.8220")
        if not latt or not lon:
            return Response(
                {'xato': 'lat va lon parametrlari kerak'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        url = 'https://api.open-meteo.com/v1/forecast'
        params = {
            'latitude': latt, 'longitude': lon,
            'current': 'temperature_2m,relative_humidity_2m,wind_speed_10m',
            'timezone': 'auto',
        }
        try:
            respon= requests.get(url, params=params, timeout=10)
            respon.raise_for_status()
        except requests.RequestException:
            return Response({'xato': 'Ob-havo API ishlamadi'},
                            status=status.HTTP_502_BAD_GATEWAY)


        cur = respon.json()['current']

        malumot = {
            'harorat': cur['temperature_2m'],
            'namlik':cur['relative_humidity_2m'],
            'shamol':cur['wind_speed_10m'],
            'vaqt':cur['time'],
        }    git push -u origin main
        serializer = ObHavoSerializer(malumot)
        return Response(serializer.data, status=status.HTTP_200_OK)     






