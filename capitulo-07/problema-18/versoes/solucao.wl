(* Problema 7.18 - Bolinha no Círculo Vertical *)

(* Dados *)
g = 9.8; l = 1.0;

(* Cálculo *)
vB = Sqrt[5*g*l];
m = 4.41/(3*g);
TB = m*g + m*vB^2/l;
TA = m*(vB^2 - 2*g*l)/l;

(* Resultado *)
Print["vB = ", NumberForm[N[vB], {3, 2}], " m/s; m = ", NumberForm[N[m], {4, 3}],
      " kg; TB - TA = ", NumberForm[N[TB - TA], {3, 2}], " N"];
