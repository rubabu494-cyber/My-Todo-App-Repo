from rest_framework.decorators import api_view , authentication_classes, permission_classes
from rest_framework.authentication import  SessionAuthentication
from rest_framework import permissions
from rest_framework import status 
from rest_framework.response import Response
from Todo.models import todo

@api_view(['POST' , 'GET'])
@authentication_classes([SessionAuthentication])
@permission_classes([permissions.IsAuthenticated])
def create_task(request):
    if request.method == 'POST':
        user = request.user
        title = request.data.get("title")
        description = request.data.get("description")
        status = request.data.get("status")

        if title is None:
            return Response({'message': 'Fill title field'},status= 400 )
        if description is None:
            return Response({'message' : 'Fill the description field'}, status=400)
        else:
            try:
                task = todo(
                    title = title,
                    description = description,
                    user = user,
                    status = status
                )
                if task.save() is None:
                    return Response({'message' : 'Task created successfully'} , status= 200)
                else:
                    return Response({'message':'Error occured while creating the task'} , status= 500)
                
            except Exception as e:
                return Response({'message': str(e)} , status= 500)
    else:
        todo_list = todo.objects.all()
        print(todo_list)
        if todo_list is None:
            return Response({'message': "empty to do list"} , status= 400)
        else:
            task_fetch=[{"title":todo.title,"description":todo.description,"status":todo.status}for todo in todo_list]
            return Response({"task":task_fetch},status=200)

        
# function based apis

@api_view(['GET'])
@authentication_classes([SessionAuthentication])
@permission_classes([permissions.IsAuthenticated])
def get_task_by_id(request ,id):
        # return query set of particular id
        user = request.user
        try:
            task = todo.objects.get(id= id , user= user)
            if task is None:
                return Response({'message': 'Task not found'} , status= 404)
            else:
                task_data = {
                    'id': task.id,
                    "title": task.title,
                    "user" : user.id,
                    "description": task.description,
                    "status": task.status
                }
                return Response({'task': task_data} , status= 200)
        except todo.DoesNotExist:
            return Response({'message': 'Task not found'} , status= 404)
        except Exception as e:
            return Response({'message': str(e)} , status= 500)
        
@api_view(['PUT'])
@authentication_classes([SessionAuthentication])
@permission_classes([permissions.IsAuthenticated])  
def update_task(request , id):
        user = request.user
        try:
            task = todo.objects.get(id= id , user=request.user)
        except todo.DoesNotExist:
                return Response({'message': 'Task not found'} , status= 404)
        title = request.data.get("title")
        description = request.data.get("description")   
        title = request.data.get("status")
        if title:
            task.title = title
        if description:
            task.description = description
        if status:
            task.status = status
        
        task.save()
        return Response({'message': 'Task updated successfully'} , status= 200)
@api_view(['DELETE'])
@authentication_classes([SessionAuthentication])
@permission_classes([permissions.IsAuthenticated])
def delete_task(request , id):
        try:
            task = todo.objects.get(id= id , user=request.user)
            if task is None:
                return Response({'message': 'Task not found'} , status= 404)
            else:
                task.delete()
                return Response({'message': 'Task deleted successfully'} , status= 200)
        except todo.DoesNotExist:
            return Response({'message': 'Task not found'} , status= status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'message': str(e)} , status= status.HTTP_500_INTERNAL_SERVER_ERROR)
            
            
    