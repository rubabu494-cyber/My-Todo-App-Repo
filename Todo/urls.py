from django.urls import path 
from Todo.apis import create_task , get_task_by_id, update_task,delete_task

urlpatterns = [
    path("create_task/" , create_task , name="create_task"),
    path("get_task_by_id/<int:id>/", get_task_by_id , name="get_task_by_id"),
    path("update_task/<int:id>/",update_task, name="update_task"),
    path("delete_task/<int:id>/",delete_task, name="delete_task"),   
]