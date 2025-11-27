#!/usr/bin/env python
# coding: utf-8

# In[2]:


hall=11.25
kit=18.0
liv=20.0
bed=10.75
bath=9.50
areas=[hall, kit, liv, bed, bath]
print(areas)


# In[3]:


hall=11.25
kit=18.0
liv=20.0
bed=10.75
bath=9.50
areas=[hall, kit, "living room", liv, bed, "bathroom", bath]
print(areas)


# In[7]:


hall=11.25
kit=18.0
liv=20.0
bed=10.75
bath=9.50
house= [["hallway", hall],
       ["kitchen", kit],
       ["living room",liv]]
print(house)
print(type(house))


# In[8]:


areas=["hallway", 11.25, "kitchen", 18.0, "living room", 20.0, "bedroom", 10.75, "bathroom", 9.50]
print(areas[1])
print(areas[-1])
print(areas[5])


# In[9]:


areas=["hallway", 11.25, "kitchen", 18.0, "living room", 20.0, "bedroom", 10.75, "bathroom", 9.50]
eat_sleep_area = areas[3] + areas[-3]
print(eat_sleep_area)


# In[14]:


areas = ["hallway", 11.25, "kitchen", 18.0, "living room", 20.0, "bedroom", 10.75, "bathroom", 9.50]
downstairs = areas[0:6]
upstairs = areas[6:-1]
print(downstairs)
print(upstairs)


# In[15]:


areas = ["hallway", 11.25, "kitchen", 18.0, "living room", 20.0, "bedroom", 9.50]
downstairs = areas[:6]
upstairs = areas[6:]
print(downstairs)
print(upstairs)


# In[16]:


x = [["a", "b", "c"],
     ["d", "e", "f"],
     ["g", "h", "i"]]
x[2][0]
x[2][:2]


# In[17]:


areas = ["hallway", 11.25, "kitchen", 18.0, "living room", 20.0, "bedroom", 10.75, "bathroom", 9.50]
areas[-1]=10.50
areas[4] = 'chill zone'
print(areas)


# In[18]:


areas = ["hallway", 11.25, "kitchen", 18.0, "chill zone", 20.0,
         "bedroom", 10.75, "bathroom", 10.50]
areas_1 = areas  + ["poolhouse", 24.5]
areas_2 = list(areas_1)
areas_2.extend(["garage", 15.45])
print(areas_1)
print(areas_2)


# In[19]:


reas = ["hallway", 11.25, "kitchen", 18.0,
        "chill zone", 20.0, "bedroom", 10.75,
         "bathroom", 10.50, "poolhouse", 24.5,
         "garage", 15.45]
del(areas[-4])
del(areas[-3])
print(areas)


# In[20]:


areas = [11.25, 18.0, 20.0, 10.75, 9.50]
areas_copy = list(areas)
areas_copy[0] = 5.0
print(areas)


# In[21]:


var1 = [1, 2, 3, 4,]
var2 = True
print(type(var1))
print(len(var1))
out2 = int(var2)


# In[22]:


help(complex)


# In[23]:


help(sorted)


# In[27]:


first=[11.25, 18.0, 20.0]
second=[10.75, 9.50]
full=first+second
full_sorted=sorted(full, reverse=True)
print(full_sorted)


# In[ ]:




