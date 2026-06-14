#calculating physics problems with their measurement and formulae
import streamlit as st
name=str(input("Enter your name:"))
print("Welcome", name)
print("Available physical quantities")
print("1)Area\n2)Volume\n3)Density\n4)Velocity\n5)Acceleration\n6)Force\n7)Impulse\n8)Work\n9)Power\n10)Pressure\n11)Strain\n12)Stress\n13)Surface Tension\n14)Frequency\n15)Angle\n16)Angular Velocity")
while True:
    physical_quantity=str(input("Enter a physical quantity to find it's value:")).title()
    if (physical_quantity=="Area"):                         #area
        length=int(input("Enter the value of length:"))
        breadth=int(input("Enter the value of breadth:"))
        Area=length*breadth
        print("Area=",Area,"cm\u00B2")
    elif (physical_quantity=="Volume"):                     #volume
        length=int(input("Enter the value of length:"))
        breadth=int(input("Enter the value of breadth:"))
        height=int(input("Enter the value of height:"))
        volume=length*breadth*height
        print("Volume=",volume,"cm\u00B3")
    elif (physical_quantity=="Density"):                    #density
        mass=int(input("Enter the value of mass:"))
        volume=int(input("Enter the value of volume:"))
        density=mass/volume
        print("Density=",density,"kg/m\u00B3")
    elif (physical_quantity=="Velocity"):                   #velocity
        displacement=int(input("Enter the value of displacement:"))
        time_interval=int(input("Enter the value of time interval:"))
        velocity=displacement/time_interval
        print("Velocity=",velocity,"m/s")
    elif (physical_quantity=="Acceleration"):               #acceleration
        velocity=int(input("Enter the value of velocity:"))
        time_interval=int(input("Enter the value of time interval"))
        acceleration=velocity/time_interval
        print("Acceleration=",acceleration,"m/s\u00B2")
    elif (physical_quantity=="Force"):                      #force
        mass=int(input("Enter the value of mass:"))
        acceleration=int(input("Enter the value of acceleration:"))
        force=mass*acceleration
        print("Force=",force,"N")
    elif (physical_quantity=="Impulse"):                     #impulse
        force=int(input("Enter the value of force:"))
        time_interval=int(input("Enter the value of time interval:"))
        impulse=force*time_interval
        print("Impulse=",impulse,"Ns")
    elif (physical_quantity=="Work"):                       #work
        force=int(input("Enter the value of force:"))
        displacement=int(input("Enter the value of displacement:"))
        work=force*displacement
        print("Work=",work,"J")
    elif (physical_quantity=="Power"):                      #power
        work=int(input("Enter the value of work:"))
        time=int(input("Enter the valueof time:"))
        power=work/time
        print("Power=",power,"W")
    elif (physical_quantity=="Pressure"):                   #pressure
        force=int(input("Enter the value of force:"))
        area=int(input("Enter the value of area:"))
        pressure=force/area
        print("Pressure=",pressure,"pascal")
    elif (physical_quantity=="Strain"):                     #strain
        change_in_length=int(input("Enter the value of change in length:"))
        initial_length=int(input("Enter the value of initial length:"))
        strain=change_in_length/initial_length
        print("Strain=",strain,"Pa")
    elif (physical_quantity=="Modulus Of Elasticity" or physical_quantity=="Elastic Modulus"):
        stress=int(input("Enter the value of stress:"))
        strain=int(input("Enter the value of strain:"))
        elastic_modulus=stress/strain
        print("Elastic modulus=",elastic_modulus,"Pa")
    elif (physical_quantity=="Stress"):                      #stress
        restoring_force=int(input("Enter the value of restoring force:"))
        area=int(input("Enter the value of area:"))
        stress=restoring_force/area
        print("Stress=",stress,"Pa")
    elif (physical_quantity=="Surface Tension"):             #surface tension
        force=int(input("Enter the value of force:"))
        length=int(input("Enter the value of length:"))
        surface_tension=force/length
        print("Surface Tension=",surface_tension,"N/m")
    elif (physical_quantity=="Frequency"):                      #frequency
        time_period=int(input("Enter the value of time period:"))
        frequency=1/time_period
        print("Frequency=",frequency,"Hz")
    elif (physical_quantity=="Angle"):                            #angle
        arc=int(input("Enter the value of arc:"))
        radius=int(input("Enter the value of radius:"))
        angle=arc/radius
        print("Angle=",angle,"\u00B0")
    elif (physical_quantity=="Angular Velocity"):               #angular velocity
        angular_displacement=int(input("Enter the value of angular displacement:"))
        time_interval=int(input("Enter the value of time interval:"))
        angular_velocity=angular_displacement/time_interval
        print("Angular Velocity=",angular_velocity,"rad/s")
    elif (physical_quantity=="Exit"):
        print("Thank You! come again")
        break
    else:
        print("Oop! Physical quantity not found\nTake a physical quantity from the list\nMake sure the spelling is correct")
            
