(* Problema 5.11 -- O Pintor na Plataforma *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
g = 9.8;
mPintor = 80; (* massa do pintor + plataforma puxando a corda 1 (kg) *)
mSistema = 120; (* massa total suspensa pela corda 1 (kg) *)
a = g/4; (* aceleracao de subida imposta *)

(* Calculo *)
(* Corda 1 sustenta o sistema todo: T1 - mSistema g = mSistema a *)
t1 = mSistema*(g + a);

(* Cordas 2 e 3 sustentam a plataforma pelas laterais: T1 = T2+T3, T2=T3 *)
t2 = t1/2; t3 = t2;

(* Normal entre pintor e plataforma *)
n = mPintor*(g + a) - t2;

(* Resultado *)
Print["Corda 1 = ", NumberForm[t1, {3, 0}], " N"];
Print["Corda 2 = ", NumberForm[t2, {3, 0}], " N"];
Print["Corda 3 = ", NumberForm[t3, {3, 0}], " N"];
Print["Pintor sobre a plataforma = ", NumberForm[n, {3, 0}], " N"];
