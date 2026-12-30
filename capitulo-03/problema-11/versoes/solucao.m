%% Dados
g = 9.8; v0 = 20.0;

%% Cálculo
Am = v0^2/g;
A_list = [0.5*Am, 0.9*Am];

%% Resultado
for A = A_list
    dl = 0.5*acos(A/Am);
    r1 = Am*sin(2*(pi/4 + dl));
    r2 = Am*sin(2*(pi/4 - dl));
    fprintf('A = %.2f m: delta = %.2f graus -> alcances %.2f e %.2f m\n', A, rad2deg(dl), r1, r2);
end
