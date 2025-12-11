# Tarea16_SXE

### Creamos una nueba BD

#### Instalamos el modulo de Contactos

<img width="594" height="276" alt="image" src="https://github.com/user-attachments/assets/ef4ff6c5-8a7c-4b7f-8dcc-a1e356576187" />

---

Activamos modo desarrolador

En el escarabajo se nos abre esta lista y pulsamos en lista Form

<img width="1913" height="728" alt="image" src="https://github.com/user-attachments/assets/95655226-8020-49fb-aabf-b6fe662df28d" />

Esta es la vista dentro del Form

<img width="1911" height="868" alt="image" src="https://github.com/user-attachments/assets/f79755a4-f7ca-4deb-811e-c46b39538c89" />

---

## Creacion del nuevo Modulo

Hay q ejecutar el siguiente comando para para crear el nuevo modulo `partner_chinese_stats` con scaffold:

```bash
docker exec -it odoo18_web odoo scaffold MaquinaCafe /mnt/extra-addons
```

<img width="953" height="72" alt="image" src="https://github.com/user-attachments/assets/09ff196a-c0fc-4ae5-b75a-d7d45ebd0720" />

---

### A continuación modifico el __manifest__

<img width="761" height="745" alt="image" src="https://github.com/user-attachments/assets/325d36d4-4c0a-4c2a-9a68-647e64fa5407" />

---

### Despues modifico el /addons/partner_chinese_stats/models/models.py

<img width="1031" height="847" alt="image" src="https://github.com/user-attachments/assets/eba2ee53-e425-4260-a09e-3aab89251d58" />

#### Para comprobar los cambios:

- Reiniciar el contenedor
- Activo el modo desarrollador
- Actualizo las aplicaciones 

#### Ya me sale el modulo:

<img width="935" height="377" alt="image" src="https://github.com/user-attachments/assets/8d8d4f8e-fb9b-4a7a-be7b-976f8977c8f2" />

#### Nuevo modulo ya instalado:

<img width="935" height="377" alt="image" src="https://github.com/user-attachments/assets/aada7884-48ae-4a14-b1a5-c85ebde07b3a" />

---

### Modificamos el archivo views.xml

<img width="953" height="474" alt="image" src="https://github.com/user-attachments/assets/d103a1c8-3266-46b5-b413-6a45be2fda74" />
<br><br>
<img width="798" height="264" alt="image" src="https://github.com/user-attachments/assets/b695f31b-9687-4ec6-ba64-f4b3442bda3d" />
<br><br>
<img width="733" height="301" alt="image" src="https://github.com/user-attachments/assets/6189eafb-93a5-44f1-ba9f-3d0c9ddae9d8" />


## Comprobación

<img width="1249" height="658" alt="image" src="https://github.com/user-attachments/assets/1950bb33-d8a9-4677-a252-c8d6c581936e" />
<br><br>
<img width="775" height="197" alt="image" src="https://github.com/user-attachments/assets/52d6b4c6-ea83-4d6c-a36c-de458f123ca3" />
---

Lista: Mostrar el Nivel de Fidelidad en color azul si es Premium/Gold (pista: decoration-info).

<img width="638" height="237" alt="image" src="https://github.com/user-attachments/assets/a77d101c-0e78-4565-8c14-810a79648c8f" />

---
Kanban: Mostrar el Código de Socio en negrita debajo del nombre.

<img width="757" height="274" alt="image" src="https://github.com/user-attachments/assets/3cf52b66-e214-4edd-8d3c-4fe82ce02566" />



