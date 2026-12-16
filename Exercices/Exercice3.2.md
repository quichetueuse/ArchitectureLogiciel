# Exercice 3.2

![plant uml](exercice3.2/plantuml_3.2.png)

```
@startuml
participant "Capteur Pression" as capteur_pression
participant "Passerelle Edge" as passerelle_edge
participant "Brocker" as brocker
participant "Service Alerte" as service_alerte
participant "Service Notification" as service_notification
actor "Smartphone Chef Equipe" as tel_pro_chef
actor "Responsable" as responsable
'Liaison
capteur_pression -> passerelle_edge : Mesure
passerelle_edge -> brocker : Publier l'alerte
brocker -> service_alerte : Transmettre l'alerte
service_alerte -> service_notification : Envoyer notification au tél du chef d'équipe
service_notification -> tel_pro_chef : Réception et notification de l'alerte
alt Notification délivrée en moins de 2 minutes
    tel_pro_chef -> service_notification: Acquitement (ACK)
    service_notification -> service_alerte: Acquitement confirmé

else Notification pas délivrée en moins de 2 minutes
    service_notification --> service_alerte : Timeout (2 min dépassées)
    service_alerte -> service_notification : Escalader au responsable
    service_notification -> responsable : Notification d'escalade
    responsable --> service_notification : Acquittement (ACK)
    service_notification --> service_alerte : Escalade acquittée
end
@enduml
```
