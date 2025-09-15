from django.http import Http404
from django.shortcuts import render
from django.http.response import JsonResponse
from .models import Guest, Movie, Reservation, Post
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import GuestSerializer, MovieSerializer, ReservationSerializer, PostSerializer
from rest_framework import status, filters
from rest_framework import generics, mixins, viewsets
from rest_framework.authentication import BasicAuthentication, TokenAuthentication
from rest_framework.permissions import IsAuthenticated, AllowAny
from .permissions import IsAuthorOrReadOnly


# 1 without REST framework and model query FBV(functional based view)
def no_rest_no_model(request):
    guests = [
        {
            'id':1,
            'name': 'omar',
            'phone': 123445365,
        },
        {
            'id':2,
            'name': 'ahmed',
            'phone': 123443455,
        },
    ]

    return JsonResponse(guests, safe=False)



# 2 model data default django without REST
def no_rest_from_model(request):
    data = Guest.objects.all()
    response = {
        'guestes': list(data.values('name', 'phone'))
    }

    return JsonResponse(response, safe=False)



# list --> GET
# pk query --> GET
# create --> POST
# update --> PUT
# delete --> DELETE

# 3 Function Based Views
# 3.1 GET POST -->
@api_view(['GET', 'POST'])
def FBV_list(request):
    try:
        # GET
        if request.method == "GET":
            guestes = Guest.objects.all()
            serializer = GuestSerializer(guestes, many=True)
            return Response(serializer.data)
        # POST
        elif request.method == "POST":
            serializer = GuestSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
        
    except Guest.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)


# 3.2 GET PUT DELETE -->
@api_view(['GET', 'PUT', 'DELETE'])
def FBV_pk(request, pk):
    try:
        guest = Guest.objects.get(pk=pk)
        # GET
        if request.method == "GET":
            serializer = GuestSerializer(guest)
            return Response(serializer.data)
        
        # PUT
        elif request.method == "PUT":
            serializer = GuestSerializer(guest, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # DELETE
        elif request.method == "DELETE":
            guest.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        
    except Guest.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)



# 4 CBV --> Class Based Views

# 4.1 GET & POST
class CBV_list(APIView):
    def get(self, request):
        guests = Guest.objects.all()
        serializer = GuestSerializer(guests, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        guests = Guest.objects.all()
        serializer = GuestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)
        

# 4.2 GET & PUT & DELETE
class CBV_pk(APIView):
    def get_object(self, pk):
        try:
            return Guest.objects.get(pk=pk)
        except Guest.DoesNotExist:
            raise Http404

    # GET
    def get(self, request, pk):
        guest = self.get_object(pk=pk)
        serilazer = GuestSerializer(guest)
        return Response(serilazer.data)
    # PUT
    def put(self, request, pk):
        guest = self.get_object(pk=pk)
        serializer = GuestSerializer(guest, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    # DELETE
    def delete(self, request, pk):
        guest = self.get_object(pk=pk)
        guest.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



# 5 Mixins
# 5.1 mixins list --> GET & POSt
class mixins_list(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer

    def get(self, request):
        return self.list(request)
    def post(self, request):
        return self.create(request)


# 5.2 mixins pk --> GET & PUT & DELETE
class mixins_pk(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):

    queryset = Guest.objects.all()
    serializer_class = GuestSerializer
    # GET one element --> retrieve
    def get(self, request, pk):
        return self.retrieve(request)
    # PUT --> update
    def put(self, request, pk):
        return self.update(request)
    # DELETE --> destroy
    def delete(self, request, pk):
        return self.destroy(request)


# 6 Generics
# 6.1 GET & POST
class generics_list(generics.ListCreateAPIView):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer
    # safety & permissions
    authentication_classes = [TokenAuthentication]
    # permission_classes = [IsAuthenticated]

# 6.1 GET & PUT & DELETE
class generics_pk(generics.RetrieveUpdateDestroyAPIView):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer


# 7 viewsets
class viewsets_guest(viewsets.ModelViewSet):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer



class viewsets_movie(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer


class viewsets_reservation(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer


# business logic 

# 8 --> find movie 
@api_view(['GET'])
def find_movie(request):
    movies = Movie.objects.filter(
        hall = request.data['hall'],
        name = request.data['name'],
    )
    serialzer = MovieSerializer(movies, many=True)
    return Response(serialzer.data)


# 9 create new reservations
@api_view(['POST'])
def new_reservation(request):

    movie = Movie.objects.get(
        hall = request.data['hall'],
        name = request.data['movie_name'],
    )
    guest = Guest()
    guest.name = request.data['name']
    guest.phone = request.data['phone']
    guest.save()
    reservation = Reservation()
    reservation.movie = movie
    reservation.guest = guest
    reservation.save()
    serializer = ReservationSerializer(reservation)
    return Response(serializer.data, status=status.HTTP_201_CREATED)



# 10 post author editor
class Post_pk(generics.RetrieveUpdateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    # permissions
    permission_classes = [IsAuthorOrReadOnly]




