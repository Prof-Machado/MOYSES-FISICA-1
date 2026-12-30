%% Problema 3.26 -- O Bombardeiro E O Carro

%% Dados
g = 9.8;
h = 300.0;
v_bomba = 50;
angulo = deg2rad(30);
v_carro = 25;

%% Calculo
vx = v_bomba*cos(angulo);
vy = v_bomba*sin(angulo);
t = (-vy + sqrt(vy^2 + 2*g*h))/g;
dist_bomba = vx*t;
dist_carro = v_carro*t;
D = (vx - v_carro)*t;

%% Resultado
fprintf('t = %.3f s\n', t);
fprintf('distancia da bomba = %.1f m\n', dist_bomba);
fprintf('distancia do carro  = %.1f m\n', dist_carro);
fprintf('D = %.1f m\n', D);
