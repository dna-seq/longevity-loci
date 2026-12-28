---
key: db-gtex-v8
database: gtex
release: "v8"
url: https://gtexportal.org/api/v2/association/singleTissueEqtl
accessed: 2026-12-28
depth: record
---

The GTEx Portal's API, version 2, asked for the significant single-tissue eQTLs of one variant in the v8 release
(`association/singleTissueEqtl?variantId=<chr_pos_ref_alt_b38>&datasetId=gtex_v8`; the variant id read from
`dataset/variant?snpId=<rsID>`, not cached). Each answer is cached by `loci fetch-supp` one record a line; every record
names its `datasetId gtex_v8`. The endpoint returns only the gene-tissue pairs GTEx calls significant: a gene absent
from an answer has no significant eQTL at the variant in any of v8's tissues, which is an absence of a signal and not a
test of that gene (a gene little expressed in the sampled adult tissues, or a rare variant, can show none). `nes` is
the normalised effect size of the alternative allele of the variant id.

## Reading 2026-12-28, record

For RM12's second point (issue 10): five rows name an effector gene for which GTEx v8 holds no eQTL at the variant.

rs11591147 (`eqtl-rs11591147.json`), every record the answer holds:

> [q1] data[0] snpId rs11591147 pos 55039974 snpIdUpper RS11591147 variantId chr1_55039974_G_T_b38 geneSymbol TMEM59 pValue 2.03947e-05 geneSymbolUpper TMEM59 datasetId gtex_v8 tissueSiteDetailId Artery_Aorta ontologyId UBERON:0001496 chromosome chr1 gencodeId ENSG00000116209.11 nes -0.413905

> [q2] data[1] snpId rs11591147 pos 55039974 snpIdUpper RS11591147 variantId chr1_55039974_G_T_b38 geneSymbol TMEM59 pValue 1.26532e-07 geneSymbolUpper TMEM59 datasetId gtex_v8 tissueSiteDetailId Testis ontologyId UBERON:0000473 chromosome chr1 gencodeId ENSG00000116209.11 nes -0.771355

2 significant single-tissue eQTL record(s), naming TMEM59.

rs13132853 (`eqtl-rs13132853.json`), every record the answer holds:

> [q3] data[0] snpId rs13132853 pos 38678394 snpIdUpper RS13132853 variantId chr4_38678394_A_G_b38 geneSymbol KLF3-AS1 pValue 0.000143782 geneSymbolUpper KLF3-AS1 datasetId gtex_v8 tissueSiteDetailId Muscle_Skeletal ontologyId UBERON:0011907 chromosome chr4 gencodeId ENSG00000231160.9 nes -0.157684

> [q4] data[1] snpId rs13132853 pos 38678394 snpIdUpper RS13132853 variantId chr4_38678394_A_G_b38 geneSymbol TLR1 pValue 3.51351e-05 geneSymbolUpper TLR1 datasetId gtex_v8 tissueSiteDetailId Esophagus_Mucosa ontologyId UBERON:0006920 chromosome chr4 gencodeId ENSG00000174125.7 nes 0.151989

> [q5] data[2] snpId rs13132853 pos 38678394 snpIdUpper RS13132853 variantId chr4_38678394_A_G_b38 geneSymbol KLF3-AS1 pValue 9.14172e-06 geneSymbolUpper KLF3-AS1 datasetId gtex_v8 tissueSiteDetailId Whole_Blood ontologyId UBERON:0013756 chromosome chr4 gencodeId ENSG00000231160.9 nes -0.16788

> [q6] data[3] snpId rs13132853 pos 38678394 snpIdUpper RS13132853 variantId chr4_38678394_A_G_b38 geneSymbol KLF3-AS1 pValue 1.41483e-05 geneSymbolUpper KLF3-AS1 datasetId gtex_v8 tissueSiteDetailId Artery_Tibial ontologyId UBERON:0007610 chromosome chr4 gencodeId ENSG00000231160.9 nes -0.153351

> [q7] data[4] snpId rs13132853 pos 38678394 snpIdUpper RS13132853 variantId chr4_38678394_A_G_b38 geneSymbol KLF3-AS1 pValue 3.17592e-05 geneSymbolUpper KLF3-AS1 datasetId gtex_v8 tissueSiteDetailId Brain_Cerebellum ontologyId UBERON:0002037 chromosome chr4 gencodeId ENSG00000231160.9 nes -0.360383

5 significant single-tissue eQTL record(s), naming KLF3-AS1, TLR1.

rs142158911 (`eqtl-rs142158911.json`), every record the answer holds:

> [q8] data[0] snpId rs142158911 pos 11079858 snpIdUpper RS142158911 variantId chr19_11079858_G_A_b38 geneSymbol SLC44A2 pValue 7.96803e-05 geneSymbolUpper SLC44A2 datasetId gtex_v8 tissueSiteDetailId Muscle_Skeletal ontologyId UBERON:0011907 chromosome chr19 gencodeId ENSG00000129353.14 nes 0.216799

> [q9] data[1] snpId rs142158911 pos 11079858 snpIdUpper RS142158911 variantId chr19_11079858_G_A_b38 geneSymbol SMARCA4 pValue 2.0353e-05 geneSymbolUpper SMARCA4 datasetId gtex_v8 tissueSiteDetailId Esophagus_Mucosa ontologyId UBERON:0006920 chromosome chr19 gencodeId ENSG00000127616.17 nes -0.133271

2 significant single-tissue eQTL record(s), naming SLC44A2, SMARCA4.

rs2736099 (`eqtl-rs2736099.json`), every record the answer holds:

> [q10] data[0] snpId rs2736099 pos 1287225 snpIdUpper RS2736099 variantId chr5_1287225_A_G_b38 geneSymbol TPPP pValue 3.92953e-05 geneSymbolUpper TPPP datasetId gtex_v8 tissueSiteDetailId Artery_Tibial ontologyId UBERON:0007610 chromosome chr5 gencodeId ENSG00000171368.11 nes 0.133118

1 significant single-tissue eQTL record(s), naming TPPP.

rs7705526 (`eqtl-rs7705526.json`), every record the answer holds:

> [q11] data[0] snpId rs7705526 pos 1285859 snpIdUpper RS7705526 variantId chr5_1285859_C_A_b38 geneSymbol CTD-2083E4.5 pValue 1.57285e-07 geneSymbolUpper CTD-2083E4.5 datasetId gtex_v8 tissueSiteDetailId Small_Intestine_Terminal_Ileum ontologyId UBERON:0001211 chromosome chr5 gencodeId ENSG00000250848.1 nes 0.488731

1 significant single-tissue eQTL record(s), naming CTD-2083E4.5.

None of the five answers names the row's gene (PCSK9, KLF3, LDLR, TERT, TERT). At rs13132853 four of five records
are KLF3-AS1's, the antisense transcript Jawinski 2025 prioritises (pmid-41044200), on the far strand of the row's
host gene KLF3.
