# Schéma de la base Airtable

## chantier

| Champ | Type |
|---|---|
| ID | formula |
| nomChantier | multilineText |
| nomClient (client) | multipleRecordLinks |
| type (client) | multipleLookupValues |
| email (client) | multipleLookupValues |
| devisTTC (devis) | multipleLookupValues |
| nbTache (tache) | count |
| nbTacheOK (tache) | count |
| nbTacheEnCours (tache) | count |
| TVA (client) | multipleLookupValues |
| statut | formula |
| adresseClient (client) | multipleLookupValues |
| dateEnvoiDevis | formula |
| KM | number |
| dateDebut | date |
| nbJr (tache) | rollup |
| nbJrDevis (tache) | rollup |
| dateFin | formula |
| CADevisHT (tache) | rollup |
| coutDevisHT (tache) | rollup |
| coutReelHT (tache) | rollup |
| ecartDevisReelHT | formula |
| margeBrut (tache) | rollup |
| margeMoyenneBrut (tache) | rollup |
| MOHT (tache) | rollup |
| MOSousTraiteHT (tache) | rollup |
| achatHT (tache) | rollup |
| coutReelHT | formula |
| MOVsAchatHT | formula |
| margeBrute% | formula |
| CADevisHT_termine (facture) | multipleLookupValues |
| CADevisHT_termine_paye (facture) | multipleLookupValues |
| CADevisHT_termine_payeRetard (facture) | multipleLookupValues |
| CADevisHT_termine_enAttente (facture) | multipleLookupValues |
| CADevisHT_termine_impaye (facture) | multipleLookupValues |
| soldeClient | formula |
| achatEngageHT (tache) | rollup |
| achatEngageTTC | formula |
| MOSousTraiteTTC | formula |
| acompteTTCPaye (devis) | multipleLookupValues |
| tresoNet | formula |
| avancementFinancier% | formula |
| n° | autoNumber |
| adresseNeobati | formula |
| ID (tache) | multipleRecordLinks |
| ID (devis) | multipleRecordLinks |
| ID (facture) | multipleRecordLinks |
| acompteTTC (devis) | multipleLookupValues |
| acompteTTC? (devis) | multipleLookupValues |
| acomptePayeTTC (devis) | multipleLookupValues |
| histoTache | multipleRecordLinks |
| ligneFacture | singleLineText |
| ligneFacture 2 | singleLineText |

## tache

| Champ | Type |
|---|---|
| IDTache | formula |
| ID (chantier) | multipleRecordLinks |
| client | formula |
| IDChantier | formula |
| mail | multipleLookupValues |
| nomTacheBrut | singleSelect |
| nomTache | formula |
| statut (chantier) | multipleLookupValues |
| photoAvant | multipleAttachments |
| crTerrain | multilineText |
| MAJCrTerrain | lastModifiedTime |
| photoApres | multipleAttachments |
| TVA (chantier) | multipleLookupValues |
| dateDebut (chantier) | multipleLookupValues |
| dateDebut | date |
| nbJr | number |
| nbJrDevis | number |
| dateFin | date |
| dateFinDevis | formula |
| ecartLivraison | formula |
| etatTache | singleSelect |
| etatOperationnel | formula |
| MAJEtatTache | lastModifiedTime |
| etat[N-1] | multipleLookupValues |
| visuel | singleSelect |
| mailStatutTache | button |
| mailStatutChantier | button |
| indiceTache | formula |
| noteTache | formula |
| achatHT | currency |
| TJMCout (ressource) | multipleLookupValues |
| TJMVente (ressource) | multipleLookupValues |
| MOHT | formula |
| MOSousTraiteHT | formula |
| coutReelHT | formula |
| coutDevisHT | formula |
| CADevisHT | formula |
| CADevisTTC | formula |
| margeBruteHT | formula |
| margeBruteHT% | formula |
| indiceMargeBrute% | formula |
| IPTache | formula |
| ID (ressource) | multipleRecordLinks |
| N-1 | multipleRecordLinks |
| N+1 | multipleRecordLinks |
| statut (ressource) | multipleLookupValues |
| DdC (ressource) | multipleLookupValues |
| DfC (ressource) | multipleLookupValues |
| dispo? | formula |
| MAJRec | lastModifiedTime |
| n° | number |
| nomClient (chantier) | multipleLookupValues |
| jalon | checkbox |
| KM (chantier) | multipleLookupValues |
| KMCout | formula |
| KMDevis | formula |
| ligneFacture | multipleRecordLinks |
| histoTache | multipleRecordLinks |
| testKanban | singleSelect |
| Copie de histoTache | singleLineText |

## histoTache

| Champ | Type |
|---|---|
| ID | formula |
| ID (chantier) | multipleRecordLinks |
| nomClient (chantier) | multipleLookupValues |
| emailClient (chantier) | multipleLookupValues |
| statut (chantier) | multipleLookupValues |
| ID (tache) | multipleRecordLinks |
| dateDebut (tache) | multipleLookupValues |
| crTerrain (tache) | multipleLookupValues |
| resume | aiText |
| photoAvant (tache) | multipleLookupValues |
| photoApres (tache) | multipleLookupValues |
| n° | autoNumber |
| Attachments | multipleAttachments |

## facture

| Champ | Type |
|---|---|
| ID | formula |
| ID (chantier) | multipleRecordLinks |
| nomClient (chantier) | multipleLookupValues |
| type (chantier) | multipleLookupValues |
| email (chantier) | multipleLookupValues |
| statut (chantier) | multipleLookupValues |
| TVA (chantier) | multipleLookupValues |
| ID (ligneFacture) | multipleRecordLinks |
| CADevisHT (ligneFacture) | rollup |
| CADevisHT_paye (ligneFacture) | rollup |
| CADevisHT_payeRetard (ligneFacture) | rollup |
| CADevisHT_enAttente (ligneFacture) | rollup |
| CADevisHT_impaye (ligneFacture) | rollup |
| devisTTC (chantier) | multipleLookupValues |
| %FactureRealiseTTC | formula |

## ligneFacture

| Champ | Type |
|---|---|
| ID | formula |
| ID (tache) | multipleRecordLinks |
| nomTache (tache) | multipleLookupValues |
| ID (client) | multipleLookupValues |
| client | formula |
| type (chantier) | multipleLookupValues |
| etatTache (tache) | multipleLookupValues |
| dateFin (tache) | multipleLookupValues |
| dateEnvoiLigneFacture | formula |
| dateLimiteLigneFacture | formula |
| dateReceptionLigneFacture | date |
| CADevisHT (tache) | multipleLookupValues |
| statutLigneFacture | formula |
| n° | autoNumber |
| email (facture) | multipleLookupValues |
| facture | multipleRecordLinks |
| nbRelance | number |
| email (tache) | multipleLookupValues |
| IDChantier (tache) | multipleLookupValues |

## client

| Champ | Type |
|---|---|
| ID | multilineText |
| typeClient | singleSelect |
| adresseClient | multilineText |
| emailClient | multilineText |
| TVA | formula |
| ID (chantier) | multipleRecordLinks |

## devis

| Champ | Type |
|---|---|
| ID | formula |
| ID (chantier) | multipleRecordLinks |
| nomClient (chantier) | multipleLookupValues |
| nomChantier (chantier) | multipleLookupValues |
| email (chantier) | multipleLookupValues |
| client | formula |
| devisValide | singleSelect |
| devisHT | currency |
| acompteHT | currency |
| TVA (chantier) | multipleLookupValues |
| nbJrDevis | number |
| devisTTC | formula |
| acompteTTC | formula |
| dateEnvoiDevis (chantier) | multipleLookupValues |
| dateDebut (chantier) | multipleLookupValues |
| dateAcompteTTC | formula |
| dateAcompteVerse | date |
| acomptePayeTTC | formula |
| acompteVerse | formula |
| n° | autoNumber |
| devisValideTxt | formula |

## expertise

| Champ | Type |
|---|---|
| expertise | multilineText |
| unite | singleSelect |
| expertise (ressource) | multipleRecordLinks |

## ressource

| Champ | Type |
|---|---|
| ID | formula |
| prenom | multilineText |
| nom | multilineText |
| statut | singleSelect |
| appartenance | singleSelect |
| ID (expertise) | multipleRecordLinks |
| TJMCout | currency |
| TJMVente | formula |
| DdC | date |
| DfC | date |
| ID (tache) | multipleRecordLinks |
| utilisateur | singleCollaborator |

```mermaid
erDiagram
    chantier {
        formula ID
        multilineText nomChantier
        multipleRecordLinks nomClient_client
        multipleLookupValues type_client
        multipleLookupValues email_client
        multipleLookupValues devisTTC_devis
        count nbTache_tache
        count nbTacheOK_tache
        count nbTacheEnCours_tache
        multipleLookupValues TVA_client
        formula statut
        multipleLookupValues adresseClient_client
        formula dateEnvoiDevis
        number KM
        date dateDebut
        rollup nbJr_tache
        rollup nbJrDevis_tache
        formula dateFin
        rollup CADevisHT_tache
        rollup coutDevisHT_tache
        rollup coutReelHT_tache
        formula ecartDevisReelHT
        rollup margeBrut_tache
        rollup margeMoyenneBrut_tache
        rollup MOHT_tache
        rollup MOSousTraiteHT_tache
        rollup achatHT_tache
        formula coutReelHT
        formula MOVsAchatHT
        formula margeBrute
        multipleLookupValues CADevisHT_termine_facture
        multipleLookupValues CADevisHT_termine_paye_facture
        multipleLookupValues CADevisHT_termine_payeRetard_facture
        multipleLookupValues CADevisHT_termine_enAttente_facture
        multipleLookupValues CADevisHT_termine_impaye_facture
        formula soldeClient
        rollup achatEngageHT_tache
        formula achatEngageTTC
        formula MOSousTraiteTTC
        multipleLookupValues acompteTTCPaye_devis
        formula tresoNet
        formula avancementFinancier
        autoNumber n
        formula adresseNeobati
        multipleRecordLinks ID_tache
        multipleRecordLinks ID_devis
        multipleRecordLinks ID_facture
        multipleLookupValues acompteTTC_devis
        multipleLookupValues acompteTTC_devis
        multipleLookupValues acomptePayeTTC_devis
        multipleRecordLinks histoTache
        singleLineText ligneFacture
        singleLineText ligneFacture_2
    }
    tache {
        formula IDTache
        multipleRecordLinks ID_chantier
        formula client
        formula IDChantier
        multipleLookupValues mail
        singleSelect nomTacheBrut
        formula nomTache
        multipleLookupValues statut_chantier
        multipleAttachments photoAvant
        multilineText crTerrain
        lastModifiedTime MAJCrTerrain
        multipleAttachments photoApres
        multipleLookupValues TVA_chantier
        multipleLookupValues dateDebut_chantier
        date dateDebut
        number nbJr
        number nbJrDevis
        date dateFin
        formula dateFinDevis
        formula ecartLivraison
        singleSelect etatTache
        formula etatOperationnel
        lastModifiedTime MAJEtatTache
        multipleLookupValues etat_N_1
        singleSelect visuel
        button mailStatutTache
        button mailStatutChantier
        formula indiceTache
        formula noteTache
        currency achatHT
        multipleLookupValues TJMCout_ressource
        multipleLookupValues TJMVente_ressource
        formula MOHT
        formula MOSousTraiteHT
        formula coutReelHT
        formula coutDevisHT
        formula CADevisHT
        formula CADevisTTC
        formula margeBruteHT
        formula margeBruteHT
        formula indiceMargeBrute
        formula IPTache
        multipleRecordLinks ID_ressource
        multipleRecordLinks N_1
        multipleRecordLinks N_1
        multipleLookupValues statut_ressource
        multipleLookupValues DdC_ressource
        multipleLookupValues DfC_ressource
        formula dispo
        lastModifiedTime MAJRec
        number n
        multipleLookupValues nomClient_chantier
        checkbox jalon
        multipleLookupValues KM_chantier
        formula KMCout
        formula KMDevis
        multipleRecordLinks ligneFacture
        multipleRecordLinks histoTache
        singleSelect testKanban
        singleLineText Copie_de_histoTache
    }
    histoTache {
        formula ID
        multipleRecordLinks ID_chantier
        multipleLookupValues nomClient_chantier
        multipleLookupValues emailClient_chantier
        multipleLookupValues statut_chantier
        multipleRecordLinks ID_tache
        multipleLookupValues dateDebut_tache
        multipleLookupValues crTerrain_tache
        aiText resume
        multipleLookupValues photoAvant_tache
        multipleLookupValues photoApres_tache
        autoNumber n
        multipleAttachments Attachments
    }
    facture {
        formula ID
        multipleRecordLinks ID_chantier
        multipleLookupValues nomClient_chantier
        multipleLookupValues type_chantier
        multipleLookupValues email_chantier
        multipleLookupValues statut_chantier
        multipleLookupValues TVA_chantier
        multipleRecordLinks ID_ligneFacture
        rollup CADevisHT_ligneFacture
        rollup CADevisHT_paye_ligneFacture
        rollup CADevisHT_payeRetard_ligneFacture
        rollup CADevisHT_enAttente_ligneFacture
        rollup CADevisHT_impaye_ligneFacture
        multipleLookupValues devisTTC_chantier
        formula FactureRealiseTTC
    }
    ligneFacture {
        formula ID
        multipleRecordLinks ID_tache
        multipleLookupValues nomTache_tache
        multipleLookupValues ID_client
        formula client
        multipleLookupValues type_chantier
        multipleLookupValues etatTache_tache
        multipleLookupValues dateFin_tache
        formula dateEnvoiLigneFacture
        formula dateLimiteLigneFacture
        date dateReceptionLigneFacture
        multipleLookupValues CADevisHT_tache
        formula statutLigneFacture
        autoNumber n
        multipleLookupValues email_facture
        multipleRecordLinks facture
        number nbRelance
        multipleLookupValues email_tache
        multipleLookupValues IDChantier_tache
    }
    client {
        multilineText ID
        singleSelect typeClient
        multilineText adresseClient
        multilineText emailClient
        formula TVA
        multipleRecordLinks ID_chantier
    }
    devis {
        formula ID
        multipleRecordLinks ID_chantier
        multipleLookupValues nomClient_chantier
        multipleLookupValues nomChantier_chantier
        multipleLookupValues email_chantier
        formula client
        singleSelect devisValide
        currency devisHT
        currency acompteHT
        multipleLookupValues TVA_chantier
        number nbJrDevis
        formula devisTTC
        formula acompteTTC
        multipleLookupValues dateEnvoiDevis_chantier
        multipleLookupValues dateDebut_chantier
        formula dateAcompteTTC
        date dateAcompteVerse
        formula acomptePayeTTC
        formula acompteVerse
        autoNumber n
        formula devisValideTxt
    }
    expertise {
        multilineText expertise
        singleSelect unite
        multipleRecordLinks expertise_ressource
    }
    ressource {
        formula ID
        multilineText prenom
        multilineText nom
        singleSelect statut
        singleSelect appartenance
        multipleRecordLinks ID_expertise
        currency TJMCout
        formula TJMVente
        date DdC
        date DfC
        multipleRecordLinks ID_tache
        singleCollaborator utilisateur
    }
    chantier }o--o{ client : "nomClient_client"
    chantier }o--o{ tache : "ID_tache"
    chantier }o--o{ devis : "ID_devis"
    chantier }o--o{ facture : "ID_facture"
    chantier }o--o{ histoTache : "histoTache"
    tache }o--o{ chantier : "ID_chantier"
    tache }o--o{ ressource : "ID_ressource"
    tache }o--o{ tache : "N_1"
    tache }o--o{ tache : "N_1"
    tache }o--o{ ligneFacture : "ligneFacture"
    tache }o--o{ histoTache : "histoTache"
    histoTache }o--o{ chantier : "ID_chantier"
    histoTache }o--o{ tache : "ID_tache"
    facture }o--o{ chantier : "ID_chantier"
    facture }o--o{ ligneFacture : "ID_ligneFacture"
    ligneFacture }o--o{ tache : "ID_tache"
    ligneFacture }o--o{ facture : "facture"
    client }o--o{ chantier : "ID_chantier"
    devis }o--o{ chantier : "ID_chantier"
    expertise }o--o{ ressource : "expertise_ressource"
    ressource }o--o{ expertise : "ID_expertise"
    ressource }o--o{ tache : "ID_tache"
```
