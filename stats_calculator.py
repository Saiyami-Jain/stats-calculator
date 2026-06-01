import statistics
import math

def run_stats_calculator():
    print("===Basic Statistics Calculator===")
    numbers= get_numbers()
    if numbers is None:
        return
    print(numbers)
    print("Mean: ",calculate_mean(numbers))
    print("Median: ",calculate_median(numbers))
    print("Mode: ",calculate_mode(numbers))
    print("Variance: ",calculate_variance(numbers))
    print("Standard deviation: ",calculate_sd(numbers))
    print("Range", calculate_range(numbers))

def get_numbers():
    raw_data=input("Enter numbers seperated by commas or spaces: ")
    cleaned_input= raw_data.replace(","," ")
    data=[]
    for item in cleaned_input.split():
        try:
            data.append(float(item))
        except ValueError:
            continue
    n=len(data)
    if not data:
        print("No valid data entered. ")
        return
    print("Sample size N=", n)
    return data

def calculate_mean(data):
    mean=sum(data)/len(data)
    return mean

def calculate_median(data):
    data=sorted(data)
    if len(data)%2==0:
        y=len(data)//2
        median_even=(data[y-1]+data[y])/2
        return median_even
    else :
        z=((len(data)+1)//2)
        median_odd=data[z-1]
        return median_odd
    
def calculate_mode(data):
    mode= statistics.multimode(data)
    if len(mode)==len(data):
        return "No mode- No values repeated"
    return mode

def calculate_variance(data): 
    mean_x=calculate_mean(data)
    sqd_differences= [(x-mean_x)**2 for x in data] 
    variance= sum(sqd_differences)/len(data) 
    return variance

def calculate_sd(data):
    sd= calculate_variance(data)
    standard_dev= math.sqrt(sd)
    return standard_dev

def calculate_range(data):
    data_range= max(data) - min(data)
    return data_range

run_stats_calculator()

