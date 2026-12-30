(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.14 *)
(* Deflexao De 90 Graus No Laboratorio *)

(* Dados *)
u = 1;
vm = {0, u/Sqrt[3]};     (* velocidade do centro de massa *)

(* Calculo *)
pM = {u, 0} - vm;         (* p_M / m, momento da particula incidente / sua massa *)
theta = ArcTan[pM[[1]], -pM[[2]]] 180/Pi;

lambda = pM.pM/(u^2 - vm.vm);     (* razao das massas M/m *)
v = Norm[pM]/lambda;

V = u/(1 + lambda);               (* velocidade do CM *)
vmLab = vm - {V, 0}; aMDir = pM/lambda - {V, 0};
thetam = Mod[ArcTan[vmLab[[1]], vmLab[[2]]] 180/Pi, 360];
thetaM = Mod[ArcTan[aMDir[[1]], aMDir[[2]]] 180/Pi, 360];

(* Resultado *)
Print["theta = ", N[theta, 3], " graus"];
Print["lambda = ", N[lambda, 3]];
Print["v = ", N[v, 4], " u"];
Print["theta_m' = ", N[thetam, 3], " graus"];
Print["theta_M' = ", N[thetaM, 3], " graus"];
