# Publicación en GitHub

Repositorio sugerido:

```text
vianova-bank-oci
```

Cuenta:

```text
franciscoleon-bot
```

## 1. Crear el repositorio vacío

En GitHub, crear un repositorio llamado:

```text
vianova-bank-oci
```

No agregar README, `.gitignore` ni licencia desde GitHub, porque el proyecto ya los contiene.

## 2. Abrir PowerShell en la carpeta del proyecto

```powershell
cd C:\ruta\donde\descomprimiste\vianova-bank-oci-final
```

Comprobar:

```powershell
Get-Location
Get-ChildItem
```

## 3. Inicializar Git

```powershell
git init
git add .
git status
git commit -m "feat: crear agente RAG de ViaNova Bank para OCI"
git branch -M main
```

## 4. Conectar con GitHub

```powershell
git remote add origin https://github.com/franciscoleon-bot/vianova-bank-oci.git
git remote -v
git push -u origin main
```

Si `origin` ya existe:

```powershell
git remote set-url origin https://github.com/franciscoleon-bot/vianova-bank-oci.git
git push -u origin main
```

## 5. Verificación de seguridad

Antes de cada push:

```powershell
git status
git check-ignore .env
```

El segundo comando debe mostrar `.env`, confirmando que la API key está excluida.

Nunca ejecutar:

```powershell
git add .env
```

## Commits posteriores sugeridos

```text
docs: mejorar instrucciones de despliegue
fix: ajustar reintentos de Gemini
feat: agregar dominio y HTTPS
chore: actualizar dependencias
```

## Actualización normal

```powershell
git add .
git commit -m "descripcion del cambio"
git push
```
