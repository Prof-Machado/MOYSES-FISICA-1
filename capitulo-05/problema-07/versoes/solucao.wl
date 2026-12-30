(* Problema 5.7 -- Bloco na Rampa com Atrito *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
g = 9.8; mu = 0.3; v0 = 5.0;
alfa = 45 Degree;

(* Calculo *)
aSubida = N[g*(Sin[alfa] + mu*Cos[alfa])]; (* desaceleracao subindo *)
aDescida = N[g*(Sin[alfa] - mu*Cos[alfa])]; (* aceleracao descendo *)

d = v0^2/(2*aSubida); (* (a) distancia maxima *)
tSubida = v0/aSubida; (* (b) tempo de subida *)
tDescida = Sqrt[2*d/aDescida]; (* (c) tempo de descida *)
vFinal = aDescida*tDescida; (* (d) velocidade final *)

(* Resultado *)
Print["(a) distancia maxima = ", NumberForm[d, {3, 2}], " m"];
Print["(b) tempo de subida  = ", NumberForm[tSubida, {3, 2}], " s"];
Print["(c) tempo de descida = ", NumberForm[tDescida, {3, 2}], " s"];
Print["(d) velocidade final = ", NumberForm[vFinal, {3, 1}], " m/s"];
