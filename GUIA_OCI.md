# Guía de despliegue en Oracle Cloud Infrastructure

## 1. Crear la instancia

En OCI:

1. Ir a **Compute → Instances → Create instance**.
2. Elegir una imagen Linux compatible con Docker.
3. Usar una forma con al menos 4 GB de RAM; 6–8 GB ofrece más margen para Sentence Transformers y FAISS.
4. Asignar una IP pública.
5. Agregar la clave SSH.

## 2. Configurar la red

Crear una regla de ingreso TCP para el puerto `7860` en un Network Security Group o Security List.

Para una demostración pública:

```text
Source CIDR: 0.0.0.0/0
Destination port: 7860
Protocol: TCP
```

Para mayor seguridad, limitar el Source CIDR a la IP pública desde la que se accederá.

OCI requiere configurar tanto la regla de red como el firewall del sistema operativo.

## 3. Conectarse por SSH

Ejemplo para Oracle Linux:

```bash
ssh -i ruta/clave_privada opc@IP_PUBLICA
```

En Ubuntu, el usuario suele ser `ubuntu`.

## 4. Instalar Docker

Instalar Docker Engine y el complemento Docker Compose siguiendo la documentación de la distribución elegida.

Verificar:

```bash
docker --version
docker compose version
```

## 5. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
cd vianova-bank-oci
```

## 6. Crear el archivo de secretos

```bash
cp .env.example .env
nano .env
```

Completar:

```env
GEMINI_API_KEY=tu_clave_real
```

No ejecutar `git add .env`.

## 7. Construir y levantar

```bash
docker compose up -d --build
```

La primera construcción descarga dependencias pesadas. El primer inicio también descarga el modelo de embeddings.

## 8. Abrir el firewall del sistema

Oracle Linux con `firewalld`:

```bash
sudo firewall-cmd --permanent --add-port=7860/tcp
sudo firewall-cmd --reload
```

Ubuntu con UFW:

```bash
sudo ufw allow 7860/tcp
```

## 9. Verificar

```bash
docker compose ps
docker compose logs -f
curl http://localhost:7860
```

Desde el navegador:

```text
http://IP_PUBLICA:7860
```

## 10. Actualizar desde GitHub

```bash
git pull
docker compose up -d --build
```

## 11. Diagnóstico

### La página no abre

```bash
docker compose ps
docker compose logs --tail=100
sudo ss -lntp | grep 7860
```

Confirmar:

- Puerto 7860 abierto en el NSG o Security List de OCI.
- Puerto 7860 abierto en el firewall Linux.
- Contenedor en estado `healthy` o `running`.
- IP pública correcta.

### Contenedor detenido por memoria

```bash
docker inspect vianova-bank --format='{{.State.OOMKilled}}'
```

Si devuelve `true`, aumentar la memoria de la instancia.

## Siguiente mejora

Después de validar el acceso por `IP:7860`, configurar dominio, Nginx y HTTPS para exponer únicamente los puertos 80 y 443.
