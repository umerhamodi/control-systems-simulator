"""MATLAB/Simulink-style control simulation in Python: PID + transfer functions."""
import numpy as np
def pid_step(kp=2.0,ki=1.0,kd=0.1,T=5,dt=0.01):
    t=np.arange(0,T,dt); y=np.zeros_like(t); integ=0; prev=0
    for i in range(1,len(t)):
        e=1-y[i-1]; integ+=e*dt; deriv=(e-prev)/dt; prev=e
        u=kp*e+ki*integ+kd*deriv
        y[i]=y[i-1]+dt*(u-y[i-1])  # first-order plant
    return t,y
def bode(omega): return 20*np.log10(1/np.sqrt(1+omega**2)), -np.degrees(np.arctan(omega))
if __name__=="__main__":
    t,y=pid_step(); print(f"Final {y[-1]:.3f}, overshoot {max(y)-1:.3f}")
