import math
def grasp(name,mass,mu,fragile_limit,stiffness=4000):
    g=9.81; min_force=mass*g/(2*mu)          # two fingers, friction holds weight
    target=min_force*1.6                     # 60% safety margin
    capped=min(target,fragile_limit)
    closure_mm=capped/stiffness*1000
    holds=2*mu*capped>=mass*g
    print(f"{name:14s} mass {mass:.2f} kg mu {mu:.2f}: min {min_force:.2f} N, target {target:.2f} N, applied {capped:.2f} N, jaw closure {closure_mm:.2f} mm, holds={holds}" + ("  [capped for fragility]" if capped<target else ""))
    return holds
def main():
    grasp("steel bolt",0.05,0.30,80); grasp("glass bottle",0.45,0.25,18)
    grasp("egg",0.06,0.40,6); grasp("wet soap",0.12,0.08,25); grasp("brick",2.2,0.55,120)
if __name__=="__main__": main()
