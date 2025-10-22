#!/usr/bin/env python
# coding: utf-8

# In[10]:


#1a.
def wrong_add_function(arg1,arg2):
   arg1_index = 0
   while arg1_index < len(arg1):
      arg_2_sum = 0
      for arg2_elements in arg2:
         print("We are making an error inside this loop.")

         # Expected correct result (pairwise addition)
         expected_value = arg1[arg1_index] + arg2[arg1_index]
         print(f"The correct answer is supposed to be: {expected_value}")

         # What the wrong code actually does
         arg_2_sum = sum([arg1[arg1_index] + i for i in arg2])
      arg1[arg1_index] = arg_2_sum  
      arg1_index += 1
   return arg1


arg1 = [1, 2, 3]
arg2 = [1, 1, 1]

wrong_add_function(arg1, arg2)


# In[5]:


#1b.
def correct_add_function(arg1, arg2):
    arg1_index = 0
    while arg1_index < len(arg1):
        arg_2_sum = 0
        for arg2_index in range(len(arg2)):
            if arg2_index == arg1_index:
                arg_2_sum = arg1[arg1_index] + arg2[arg2_index]
        arg1[arg1_index] = arg_2_sum
        arg1_index += 1
    return arg1


# Test
arg1 = [1, 2, 3]
arg2 = [1, 1, 1]

print(correct_add_function(arg1, arg2))


# In[23]:


#2a/b.
def wrong_add_function(arg1,arg2):
   #numeric section
   if sum([type(i)==int for i in arg1])==len(arg1) and \
      sum([type(i)==int for i in arg2])==len(arg2):
         arg1_index=0
         while arg1_index < len(arg1):
            arg_2_sum = 0
            for arg2_index in range(len(arg2)):
                if arg2_index == arg1_index:
                    arg_2_sum = arg1[arg1_index] + arg2[arg2_index]
            arg1[arg1_index] = arg_2_sum
            arg1_index += 1
         return arg1
   #string section
   elif sum([type(i)==str for i in arg1])==len(arg1) and \
      sum([type(i)==str for i in arg2])==len(arg2):
         arg1_index=0
         while arg1_index < len(arg1):
            arg_2_sum = ''
            for arg2_elements in arg2:
               arg_2_sum += arg2_elements
            arg1[arg1_index]=arg1[arg1_index]+str(arg_2_sum)
            arg1_index+=1
         return arg1

def exception_add_function(arg1, arg2):
    try:
        # Check input types before calling the main function
        if not (all(isinstance(i, type(arg1[0])) for i in arg1)):
            for idx, val in enumerate(arg1):
                if type(val) != type(arg1[0]):
                    return f"Your input argument 1 at element {idx} is not of the expected type. Please change this and rerun."
        if not (all(isinstance(i, type(arg2[0])) for i in arg2)):
            for idx, val in enumerate(arg2):
                if type(val) != type(arg2[0]):
                    return f"Your input argument 2 at element {idx} is not of the expected type. Please change this and rerun."

        # Now safe to call the function
        result = wrong_add_function(arg1, arg2)
        if result is None:
            # Catch the “no valid type section matched” case
            return "Your input lists contain unsupported or mismatched types. Please fix and rerun."
        return result

    except Exception as e:
        return f"An unexpected error occurred: {e}"


# --- Test cases ---
arg_str_1 = ['1', '2', '3']
arg_str_2 = ['1', '1', 1]  # Mixed types in arg2

print(exception_add_function(arg_str_1, arg_str_2))


# In[27]:


#2a/c.
def wrong_add_function(arg1,arg2):
   #numeric section
   if sum([type(i)==int for i in arg1])==len(arg1) and \
      sum([type(i)==int for i in arg2])==len(arg2):
         arg1_index=0
         while arg1_index < len(arg1):
            arg_2_sum = 0
            for arg2_index in range(len(arg2)):
                if arg2_index == arg1_index:
                    arg_2_sum = arg1[arg1_index] + arg2[arg2_index]
            arg1[arg1_index] = arg_2_sum
            arg1_index += 1
         return arg1
   #string section
   elif sum([type(i)==str for i in arg1])==len(arg1) and \
      sum([type(i)==str for i in arg2])==len(arg2):
         arg1_index=0
         while arg1_index < len(arg1):
            arg_2_sum = ''
            for arg2_elements in arg2:
               arg_2_sum += arg2_elements
            arg1[arg1_index]=arg1[arg1_index]+str(arg_2_sum)
            arg1_index+=1
         return arg1


def correction_add_function(arg1, arg2):
    #Check if arg1 is mixed type
    if not all(isinstance(x, type(arg1[0])) for x in arg1):
        arg1_str = [str(x) for x in arg1]
    else:
        arg1_str = arg1

    #Check if arg2 is mixed type
    if not all(isinstance(x, type(arg2[0])) for x in arg2):
        arg2_str = [str(x) for x in arg2]
    else:
        arg2_str = arg2

    #Call the original function with possibly corrected types
    result = wrong_add_function(arg1_str, arg2_str)

    #If the original function returned None (no matching type section), try string section
    if result is None:
        arg1_str = [str(x) for x in arg1_str]
        arg2_str = [str(x) for x in arg2_str]
        result = wrong_add_function(arg1_str, arg2_str)

    return result


#Test
arg_str_1 = ['1','2','3']
arg_str_2 = ['1','1',1]

print(correction_add_function(arg_str_1, arg_str_2))


# In[ ]:




