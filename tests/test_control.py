from control_sim import pid_step
def test_settles():
 t,y=pid_step(); assert abs(y[-1]-1)<0.05
