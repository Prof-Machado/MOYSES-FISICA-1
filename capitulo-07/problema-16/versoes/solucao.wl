(* Problema 7.16 - Carro em Potência Máxima *)

(* Dados *)
m = 1000.0; v0 = 10.0; P = 5*10^4; T = 8.0; dt = 1*10^-4;

(* Integração numérica (Euler): m dv/dt = P/v *)
n = Round[T/dt];
v = v0;
Do[v = v + P/(m*v)*dt, {n}];

(* Fórmula fechada: (1/2) m v^2 - (1/2) m v0^2 = P*T *)
vf = Sqrt[v0^2 + 2*P*T/m];

(* Resultado *)
Print["integração de m dv/dt = P/v: v = ", NumberForm[v, {6, 4}],
      " m/s; fórmula = ", NumberForm[N[vf], {6, 4}], " m/s"];
