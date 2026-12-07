def fun(message,n):
    if n==0:
        return
    print(message)    
    fun("hello",n-1)    
fun("hello",3)    