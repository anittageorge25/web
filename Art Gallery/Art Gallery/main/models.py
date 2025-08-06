from django.db import models

# Create your models here.

class login(models.Model):
    login_id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=225)
    password=models.CharField(max_length=225)
    usertype=models.CharField(max_length=225)

class profile(models.Model):
    profile_id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=225)
    place=models.CharField(max_length=225)
    phone=models.CharField(max_length=225)
    email=models.EmailField(max_length=225)

class user(models.Model):
    user_id=models.AutoField(primary_key=True)
    login=models.ForeignKey(login,on_delete=models.CASCADE)
    fname=models.CharField(max_length=225)
    lname=models.CharField(max_length=225)
    place=models.CharField(max_length=225)
    phone=models.CharField(max_length=225)
    email=models.EmailField(max_length=225)
    pincode=models.CharField(max_length=225)
    user_description=models.CharField(max_length=1000)
    address=models.CharField(max_length=1000)

class category(models.Model):
    category_id=models.AutoField(primary_key=True)
    category_name=models.CharField(max_length=225)



class size_det(models.Model):
    size_det_id=models.AutoField(primary_key=True)
    size_details=models.CharField(max_length=225)
    amount=models.CharField(max_length=225)


class arts(models.Model):
    arts_id=models.AutoField(primary_key=True)
    category=models.ForeignKey(category,on_delete=models.CASCADE)
    size_det=models.ForeignKey(size_det,on_delete=models.CASCADE)
    arts_name=models.CharField(max_length=225)
    image=models.ImageField(upload_to='static/media')
    amount=models.CharField(max_length=225)
    a_description=models.CharField(max_length=1000)


class artworks(models.Model):
    artworks_id=models.AutoField(primary_key=True)
    uploadimage=models.ImageField(upload_to='static/media')
 
class booking(models.Model):
    booking_id=models.AutoField(primary_key=True)
    arts=models.ForeignKey(arts,on_delete=models.CASCADE)
    size_det=models.ForeignKey(size_det,on_delete=models.CASCADE)
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    amount=models.CharField(max_length=225)
    date=models.CharField(max_length=225)
    status=models.CharField(max_length=225)

class request_det (models.Model):
    request_det_id=models.AutoField(primary_key=True)
    category=models.ForeignKey(category,on_delete=models.CASCADE)
    size_det=models.ForeignKey(size_det,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='static/media')
    caption=models.CharField(max_length=225)
    amount=models.CharField(max_length=225)
    date=models.CharField(max_length=225)
    status =models.CharField(max_length=225)
    description =models.CharField(max_length=1000)
    delivery_date =models.CharField(max_length=225)
    frame =models.CharField(max_length=225)
    user=models.ForeignKey(user,on_delete=models.CASCADE)

class payment (models.Model):
    payment_id=models.AutoField(primary_key=True)
    booking_id=models.CharField(max_length=225)
    booking_type=models.CharField(max_length=225)
    amount=models.CharField(max_length=225)
    date=models.CharField(max_length=225)
    
class review (models.Model):
    review_id=models.AutoField(primary_key=True)
    booking_id=models.CharField(max_length=225)
    review_type=models.CharField(max_length=225)
    rate=models.CharField(max_length=225)
    review_des=models.CharField(max_length=225)
    date=models.CharField(max_length=225)

class complaint (models.Model):
    complaint_id=models.AutoField(primary_key=True)
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    complaint_des=models.CharField(max_length=225)
    reply=models.CharField(max_length=225)
    date=models.CharField(max_length=225)


class wishlist (models.Model):
    wishlist_id=models.AutoField(primary_key=True)
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    arts=models.ForeignKey(arts,on_delete=models.CASCADE)