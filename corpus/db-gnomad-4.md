---
key: db-gnomad-4
database: gnomad
release: "4"
url: https://github.com/broadinstitute/gnomad-blog/blob/main/content/posts/2023-11-gnomad-v4-0.md
accessed: 2026-11-16
depth: record
---

gnomAD's own v4.0 release announcement, read from the source of its blog post in the Broad's public repository
(`broadinstitute/gnomad-blog`, `content/posts/2023-11-gnomad-v4-0.md`, cached by `loci fetch-supp` as a text file);
the page on gnomad.broadinstitute.org renders in the browser only. Each quote is a line as cached.

## Reading 2026-11-16, record

> [q1] Today, we are delighted to announce the release of gnomAD v4, which includes data from 807,162 total individuals. This release is nearly **5x** larger than the combined v2/v3 releases and consists of two callsets: exome sequencing data from 730,947 individuals, including 416,555 individuals from the [UK Biobank](https://www.ukbiobank.ac.uk/), and genome sequencing data from 76,215 individuals.

> [q2] However, the new inclusion of cohorts such as the UK Biobank means that the proportion of samples with European ancestry is higher than in previous releases.

gnomAD v4's exomes are 730,947 people, 416,555 of them UK Biobank's (q1, 57 %), and UK Biobank's inclusion raises the
European share (q2). The ancestry breakdown is an image in the post, so the non-Finnish European exome total is not
quoted; derived from Ensembl 116's exome line at rs41419545 (3,534 copies at 0.003178, db-ensembl-116#q901) it is about
1.11 million alleles, about 556,000 people. UK Biobank's 416,555 would be up to 75 % of that; how many of them fall
outside the non-Finnish European group is not printed. Ensembl 116's records do not name the gnomAD minor release
they read; the totals match v4's. For D35.6, rows 121 and 140.

## Reading 2026-11-16, record

> [q3] The 76,156 genomes from [gnomAD v3.1.2](https://gnomad.broadinstitute.org/news/2021-10-gnomad-v3-1-2-minor-release/) have been included in gnomAD v4.

> [q4] to ensure no overlap between the exomes and genomes

gnomAD v4's genomes are v3.1.2's 76,156 (q3), a 2021 release, before UK Biobank's exomes entered gnomAD, and kept
apart from the exomes in v4 (q4): so the genome frequencies (row 140's 0.334 %, db-ensembl-116#q902) are not UK
Biobank's people. For D35.6 shown on row 140, batch fourteen (D37).

## Reading 2026-11-19, record

> [q5] data.variant variant_id 18-50083001-C-T chrom 18 pos 50083001 ref C alt T exome null

> [q6] data.variant.genome.populations[27] id nfe ac 32 an 68036

> [q7] data.variant.genome.populations[24] id afr ac 5469 an 41550

> [q8] data.variant.genome.populations[21] id asj ac 0 an 3472

> [q9] data.variant.genome.populations[6] id fin ac 0 an 10620

> [q10] data.variant.genome ac 5775 an 152318

gnomAD v4's variant record for rs78441534, read through gnomAD's public API (dataset gnomad_r4) and cached by
`loci fetch-supp`, since Ensembl's REST service refused through the proxy on 2026-11-19 (503). GRCh38 18:50,083,001
C>T (q5), genomes only (no exome call). T in 32 of 68,036 non-Finnish European alleles (0.047 %, q6), 5,469 of 41,550
African (13.2 %, q7), none of 3,472 Ashkenazi (q8) or 10,620 Finnish (q9); 3.8 % over all genomes (q10). For row 175.

## Reading 2026-11-19, record

> [q11] data.variant.genome.populations[226] id 1kg:ceu ac 1 an 238

> [q12] data.variant.genome.populations[256] id 1kg:ibs ac 1 an 208

> [q13] data.variant.genome.populations[259] id 1kg:gbr ac 0 an 174

> [q14] data.variant.genome.populations[220] id 1kg:tsi ac 0 an 206

> [q15] data.variant.genome.populations[238] id 1kg:fin ac 0 an 196

The 1000 Genomes European samples in the same record (gnomAD's HGDP and 1000 Genomes subset): T in 1 of 238 CEU
alleles, 1 of 208 IBS, none of 174 GBR, 206 TSI or 196 FIN, 2 of 1,022 in all (0.2 %): rare, a second reference
agreeing with the non-Finnish European genomes (q6) and the NECS controls. For row 175.

## Reading 2026-11-19, supplement

> [q16] data.variant variant_id 10-133370917-C-G chrom 10 pos 133370917 ref C alt G

> [q17] data.variant.genome.populations[27] id nfe ac 64574 an 68010

> [q18] data.variant.genome.populations[226] id 1kg:ceu ac 226 an 238

> [q19] data.variant.genome.populations[259] id 1kg:gbr ac 166 an 174

rs7894051 (Yashin 2015's ECHS1 SNP) in gnomAD v4 by rsID (`variant-rs7894051-gnomad_r4.json`, the GraphQL API; Ensembl's
REST service refused through the proxy on 2026-11-19): GRCh38 10:133,370,917 C/G (q16). G is the common allele: in
the non-Finnish European genomes C is 3,436 of 68,010 alleles, 5.1 % (q17); 1000 Genomes' CEU 12 of 238 (5.0 %, q18)
and GBR 8 of 174 (4.6 %, q19). Yashin's Framingham minor allele frequency is 0.20 in women and 0.25 in men
(pmid-25918517 q4, q9), four to five times the reference. Every large deposit read for row 176 has C near 0.05 too.
The GRCh37 position, 10:135,184,421, is the deposits' own (gnomAD v2.1's record, `variant-rs7894051-gnomad_r2_1.json`,
agrees). For row 176.

## Reading 2026-11-20, supplement

> [q20] data.variant variant_id 14-90303866-C-G chrom 14 pos 90303866 ref C alt G

> [q21] data.variant.genome.populations[27] id nfe ac 67982 an 68046

> [q22] data.variant.genome.populations[24] id afr ac 36448 an 41530

> [q23] data.variant variant_id 14-90770210-C-G chrom 14 pos 90770210 ref C alt G

> [q24] data.variant.genome.populations[15] id nfe ac 15421 an 15430

> [q25] data.variant.genome.populations[6] id fin ac 10613 an 10614

rs4904670 (Yashin 2015's NRDE2 SNP). gnomAD v4 has no record by the rsID (a multi-allelic site), so it is read by its
variant id, `variant-14-90303866-C-G.json`: GRCh38 14:90,303,866, reference C, G the allele nearly everyone carries
(q20). In the non-Finnish European genomes C is 64 of 68,046 alleles, 0.09 % (q21); in the African genomes 5,082 of
41,530, 12.2 % (q22). gnomAD v2.1 (`variant-rs4904670-gnomad_r2_1.json`) puts it at GRCh37 14:90,770,210 (q23), C 9 of
15,430 non-Finnish European alleles, 0.06 % (q24). v4's Finnish genomes carry C on 1 of 10,614 alleles (q25). Yashin's Framingham minor allele frequency is 0.13 in women and
0.20 in men (pmid-25918517 q5, q8), more than a hundred times the European reference. For row 177.

> [q26] data.variant.genome.populations[15] id nfe ac 1 an 15368

> [q27] data.variant.genome.populations[15] id nfe ac 2 an 15368

> [q28] data.variant.genome.populations[15] id nfe ac 15420 an 15420

> [q29] data.variant.exome.populations[12] id nfe ac 0 an 1104876

> [q30] data.variant.exome ac 1 an 1450716

gnomAD's non-Finnish Europeans at the Yashin SNPs the authors' QC dropped: TLK2 rs12949468 (v2.1, 17-60593816-G-A) A
on 1 of 15,368 genome alleles (q26); C1QTNF5 rs4639950 (v2.1, 11-119216555-T-C) C on 2 of 15,368 (q27); GLIS1 rs3006879
(v2.1, 1-54045548-G-A) A on all 15,420, G absent (q28). CYP51A1 rs2229188 (v4, `variant-7-92134309-A-G.json`, no genome
record): G on 0 of 1,104,876 non-Finnish European exome alleles (q29), 1 of 1,450,716 in all (q30). The other three
(rs2292664, rs5491, rs217237) are multi-allelic and read from 1000 Genomes (db-ensembl-116 q1262 to q1268). Yashin's
minor allele frequencies, 0.02 to 0.16, are at alleles Europeans do not carry. For the D42.10 no-rows.

## Reading 2026-12-14, record

> [q31] data.variant.genome.populations[27] id nfe ac 26730 an 67876 homozygote_count 5267

> [q32] data.variant.exome.populations[12] id nfe ac 444872 an 1104308 homozygote_count 90359

> [q33] data.variant.genome.populations[27] id nfe ac 24126 an 67934 homozygote_count 4247

> [q34] data.variant.genome.populations[27] id nfe ac 41108 an 67968 homozygote_count 12432

> [q35] data.variant.genome.populations[12] id eas ac 3319 an 5162 homozygote_count 1075

> [q36] data.variant.exome.populations[21] id eas ac 20599 an 33088 homozygote_count 6397

> [q37] data.variant.genome.populations[27] id nfe ac 40614 an 67992 homozygote_count 12117

> [q38] data.variant.exome.populations[12] id nfe ac 386921 an 638566 homozygote_count 118411

> [q39] data.variant.genome.populations[27] id nfe ac 30229 an 67930 homozygote_count 6619

> [q40] data.variant.genome.populations[27] id nfe ac 34773 an 67962 homozygote_count 8923

> [q41] data.variant.genome.populations[27] id nfe ac 37244 an 67908 homozygote_count 10209

> [q42] data.variant.genome.populations[27] id nfe ac 26647 an 67956 homozygote_count 5332

> [q43] data.variant.genome.populations[27] id nfe ac 36503 an 67948 homozygote_count 9879

> [q44] data.variant.genome.populations[27] id nfe ac 25325 an 67820 homozygote_count 4761

> [q45] data.variant.genome.populations[27] id nfe ac 47341 an 67862 homozygote_count 16551

> [q46] data.variant.genome.populations[27] id nfe ac 25161 an 67880 homozygote_count 4653

> [q47] data.variant.genome.populations[27] id nfe ac 21102 an 67900 homozygote_count 3351

> [q48] data.variant.genome.populations[27] id nfe ac 20972 an 67978 homozygote_count 3251

> [q49] data.variant.genome.populations[27] id nfe ac 21538 an 67946 homozygote_count 3414

> [q50] data.variant.genome.populations[27] id nfe ac 41573 an 67910 homozygote_count 12829

> [q51] data.variant.genome.populations[27] id nfe ac 23254 an 67944 homozygote_count 4025

> [q52] data.variant.genome.populations[27] id nfe ac 26083 an 67856 homozygote_count 4985

> [q53] data.variant.genome.populations[27] id nfe ac 32697 an 67974 homozygote_count 7866

> [q54] data.variant.genome.populations[27] id nfe ac 34603 an 67888 homozygote_count 8850

> [q55] data.variant.genome.populations[27] id nfe ac 19924 an 67924 homozygote_count 2974

> [q56] data.variant.genome.populations[27] id nfe ac 31138 an 67966 homozygote_count 7162

> [q57] data.variant.genome.populations[27] id nfe ac 30142 an 67666 homozygote_count 6733

> [q58] data.variant.genome.populations[27] id nfe ac 21036 an 67968 homozygote_count 3263

> [q59] data.variant.exome.populations[12] id nfe ac 81562 an 261660 homozygote_count 12873

> [q60] data.variant.genome.populations[27] id nfe ac 32432 an 67706 homozygote_count 7721

> [q61] data.variant.genome.populations[27] id nfe ac 43462 an 67900 homozygote_count 13913

> [q62] data.variant.genome.populations[27] id nfe ac 31680 an 67946 homozygote_count 7313

> [q63] data.variant.exome.populations[12] id nfe ac 494956 an 1043472 homozygote_count 116890

> [q64] data.variant.genome.populations[27] id nfe ac 32196 an 67946 homozygote_count 7676

> [q65] data.variant.genome.populations[27] id nfe ac 28328 an 67964 homozygote_count 5925

> [q66] data.variant.genome.populations[27] id nfe ac 22019 an 67966 homozygote_count 3615

> [q67] data.variant.genome.populations[27] id nfe ac 21914 an 67964 homozygote_count 3571

> [q68] data.variant.genome.populations[27] id nfe ac 33486 an 67868 homozygote_count 8262

> [q69] data.variant.genome.populations[27] id nfe ac 36181 an 56840 homozygote_count 9813

> [q70] data.variant.exome.populations[12] id nfe ac 198967 an 394998 homozygote_count 59309

> [q71] data.variant.genome.populations[12] id eas ac 4360 an 5156 homozygote_count 1835

> [q72] data.variant.exome.populations[21] id eas ac 32655 an 39698 homozygote_count 13489

> [q73] data.variant.genome.populations[27] id nfe ac 27548 an 68002 homozygote_count 5582

> [q74] data.variant.exome.populations[12] id nfe ac 455546 an 1111978 homozygote_count 93367

> [q75] data.variant.genome.populations[27] id nfe ac 24200 an 67866 homozygote_count 4341

> [q76] data.variant.genome.populations[27] id nfe ac 34646 an 67698 homozygote_count 8982

> [q77] data.variant.genome.populations[27] id nfe ac 19415 an 68002 homozygote_count 2792

> [q78] data.variant.genome.populations[27] id nfe ac 22307 an 67990 homozygote_count 3772

> [q79] data.variant.genome.populations[27] id nfe ac 19840 an 67946 homozygote_count 2896

> [q80] data.variant.exome.populations[12] id nfe ac 0 an 2 homozygote_count 0

> [q81] data.variant.genome.populations[27] id nfe ac 38527 an 67924 homozygote_count 10987

> [q82] data.variant.genome.populations[24] id afr ac 25611 an 41416 homozygote_count 7930

> [q83] data.variant.genome.populations[27] id nfe ac 38139 an 67886 homozygote_count 10728

gnomAD v4 by variant id, per population the alternate allele's count `ac`, the alleles called `an` and the alternate homozygotes `homozygote_count`. Genotype counts are derived: alternate homozygotes as printed, heterozygotes ac − 2 × homozygotes, reference homozygotes an/2 − heterozygotes − alternate homozygotes; where a variant has genome and exome records the two are summed (issue 10, point 1).

rs2228145 (row 8, `genotypes-1-154454494-A-C.json`, alternate allele C), non-Finnish Europeans (q31 and q32): genomes A/C 16,196, A/A 12,475, C/C 5,267; exomes A/C 264,154, A/A 197,641, C/C 90,359; together A/C 280,350, A/A 210,116, C/C 95,626; 586,092 people.
rs2758603 (row 9, `genotypes-1-156229203-T-C.json`, alternate allele C), non-Finnish Europeans (q33): genomes C/T 15,632, T/T 14,088, C/C 4,247; 33,967 people.
rs980183 (row 14, `genotypes-2-59084401-G-A.json`, alternate allele A), non-Finnish Europeans (q34): genomes A/G 16,244, A/A 12,432, G/G 5,308; 33,984 people.
rs1043943 (row 18, `genotypes-3-14141910-T-C.json`, alternate allele C), East Asians (q35 and q36): genomes C/T 1,169, C/C 1,075, T/T 337; exomes C/T 7,805, C/C 6,397, T/T 2,342; together C/T 8,974, C/C 7,472, T/T 2,679; 19,125 people.
rs1043943 (row 18, `genotypes-3-14141910-T-C.json`, alternate allele C), non-Finnish Europeans (q37 and q38): genomes C/T 16,380, C/C 12,117, T/T 5,499; exomes C/T 150,099, C/C 118,411, T/T 50,773; together C/T 166,479, C/C 130,528, T/T 56,272; 353,279 people.
rs2643826 (row 20, `genotypes-3-27521497-C-T.json`, alternate allele T), non-Finnish Europeans (q39): genomes C/T 16,991, C/C 10,355, T/T 6,619; 33,965 people.
rs9872864 (row 21, `genotypes-3-49754590-A-G.json`, alternate allele G), non-Finnish Europeans (q40): genomes A/G 16,927, G/G 8,923, A/A 8,131; 33,981 people.
rs472103 (row 24, `genotypes-3-173404702-A-C.json`, alternate allele C), non-Finnish Europeans (q41): genomes A/C 16,826, C/C 10,209, A/A 6,919; 33,954 people.
rs61348208 (row 25, `genotypes-4-3087837-C-T.json`, alternate allele T), non-Finnish Europeans (q42): genomes C/T 15,983, C/C 12,663, T/T 5,332; 33,978 people.
rs17499404 (row 27, `genotypes-4-38383858-G-A.json`, alternate allele A), non-Finnish Europeans (q43): genomes A/G 16,745, A/A 9,879, G/G 7,350; 33,974 people.
rs36072649 (row 29, `genotypes-4-140017956-T-A.json`, alternate allele A), non-Finnish Europeans (q44): genomes A/T 15,803, T/T 13,346, A/A 4,761; 33,910 people.
rs649357 (row 31, `genotypes-5-29426329-A-C.json`, alternate allele C), non-Finnish Europeans (q45): genomes C/C 16,551, A/C 14,239, A/A 3,141; 33,931 people.
rs2149954 (row 33, `genotypes-5-158393594-C-T.json`, alternate allele T), non-Finnish Europeans (q46): genomes C/T 15,855, C/C 13,432, T/T 4,653; 33,940 people.
rs6902687 (row 36, `genotypes-6-28445714-T-C.json`, alternate allele C), non-Finnish Europeans (q47): genomes T/T 16,199, C/T 14,400, C/C 3,351; 33,950 people.
rs7742789 (row 40, `genotypes-6-43378065-C-T.json`, alternate allele T), non-Finnish Europeans (q48): genomes C/C 16,268, C/T 14,470, T/T 3,251; 33,989 people.
rs1627804 (row 42, `genotypes-6-107079224-C-A.json`, alternate allele A), non-Finnish Europeans (q49): genomes C/C 15,849, A/C 14,710, A/A 3,414; 33,973 people.
rs2802292 (row 43, `genotypes-6-108587315-G-T.json`, alternate allele T), non-Finnish Europeans (q50): genomes G/T 15,915, T/T 12,829, G/G 5,211; 33,955 people.
rs12705966 (row 50, `genotypes-7-114608796-A-G.json`, alternate allele G), non-Finnish Europeans (q51): genomes A/G 15,204, A/A 14,743, G/G 4,025; 33,972 people.
rs56179563 (row 51, `genotypes-7-130045757-G-A.json`, alternate allele A), non-Finnish Europeans (q52): genomes A/G 16,113, G/G 12,830, A/A 4,985; 33,928 people.
rs11783562 (row 54, `genotypes-8-30981030-T-G.json`, alternate allele G), non-Finnish Europeans (q53): genomes G/T 16,965, T/T 9,156, G/G 7,866; 33,987 people.
rs1556516 (row 57, `genotypes-9-22100177-G-C.json`, alternate allele C), non-Finnish Europeans (q54): genomes C/G 16,903, C/C 8,850, G/G 8,191; 33,944 people.
rs35198068 (row 63, `genotypes-10-112995025-T-C.json`, alternate allele C), non-Finnish Europeans (q55): genomes T/T 17,012, C/T 13,976, C/C 2,974; 33,962 people.
rs4755737 (row 65, `genotypes-11-43770315-G-A.json`, alternate allele A), non-Finnish Europeans (q56): genomes A/G 16,814, G/G 10,007, A/A 7,162; 33,983 people.
rs11065979 (row 71, `genotypes-12-111621753-C-T.json`, alternate allele T), non-Finnish Europeans (q57): genomes C/T 16,676, C/C 10,424, T/T 6,733; 33,833 people.
rs61978928 (row 76, `genotypes-14-74855011-T-C.json`, alternate allele C), non-Finnish Europeans (q58 and q59): genomes T/T 16,211, C/T 14,510, C/C 3,263; exomes T/T 62,141, C/T 55,816, C/C 12,873; together T/T 78,352, C/T 70,326, C/C 16,136; 164,814 people.
rs28455998 (row 78, `genotypes-15-41138771-T-A.json`, alternate allele A), non-Finnish Europeans (q60): genomes A/T 16,990, T/T 9,142, A/A 7,721; 33,853 people.
rs8042849 (row 80, `genotypes-15-78525587-C-T.json`, alternate allele T), non-Finnish Europeans (q61): genomes C/T 15,636, T/T 13,913, C/C 4,401; 33,950 people.
rs6224 (row 81, `genotypes-15-90880313-G-T.json`, alternate allele T), non-Finnish Europeans (q62 and q63): genomes G/T 17,054, G/G 9,606, T/T 7,313; exomes G/T 261,176, G/G 143,670, T/T 116,890; together G/T 278,230, G/G 153,276, T/T 124,203; 555,709 people.
rs4783780 (row 82, `genotypes-16-52537524-A-C.json`, alternate allele C), non-Finnish Europeans (q64): genomes A/C 16,844, A/A 9,453, C/C 7,676; 33,973 people.
rs1421085 (row 83, `genotypes-16-53767042-T-C.json`, alternate allele C), non-Finnish Europeans (q65): genomes C/T 16,478, T/T 11,579, C/C 5,925; 33,982 people.
rs3764261 (row 84, `genotypes-16-56959412-C-A.json`, alternate allele A), non-Finnish Europeans (q66): genomes C/C 15,579, A/C 14,789, A/A 3,615; 33,983 people.
rs940088 (row 88, `genotypes-17-49068486-T-C.json`, alternate allele C), non-Finnish Europeans (q67): genomes T/T 15,639, C/T 14,772, C/C 3,571; 33,982 people.
rs12461964 (row 95, `genotypes-19-40835324-A-G.json`, alternate allele G), non-Finnish Europeans (q68): genomes A/G 16,962, A/A 8,710, G/G 8,262; 33,934 people.
rs1049053 (row 103, `genotypes-6-32666628-C-T.json`, alternate allele T), non-Finnish Europeans (q69 and q70): genomes C/T 16,555, T/T 9,813, C/C 2,052; exomes C/T 80,349, T/T 59,309, C/C 57,841; together C/T 96,904, T/T 69,122, C/C 59,893; 225,919 people.
rs13963 (row 116, `genotypes-3-45035631-G-A.json`, alternate allele A), East Asians (q71 and q72): genomes A/A 1,835, A/G 690, G/G 53; exomes A/A 13,489, A/G 5,677, G/G 683; together A/A 15,324, A/G 6,367, G/G 736; 22,427 people.
rs13963 (row 116, `genotypes-3-45035631-G-A.json`, alternate allele A), non-Finnish Europeans (q73 and q74): genomes A/G 16,384, G/G 12,035, A/A 5,582; exomes A/G 268,812, G/G 193,810, A/A 93,367; together A/G 285,196, G/G 205,845, A/A 98,949; 589,990 people.
rs9275160 (row 159, `genotypes-6-32684843-G-A.json`, alternate allele A), non-Finnish Europeans (q75): genomes A/G 15,518, G/G 14,074, A/A 4,341; 33,933 people.
rs13141210 (row 162, `genotypes-4-67025923-C-T.json`, alternate allele T), non-Finnish Europeans (q76): genomes C/T 16,682, T/T 8,982, C/C 8,185; 33,849 people.
rs16843603 (row 163, `genotypes-4-2926850-T-C.json`, alternate allele C), non-Finnish Europeans (q77): genomes T/T 17,378, C/T 13,831, C/C 2,792; 34,001 people.
rs3131621 (row 165, `genotypes-6-31457722-A-G.json`, alternate allele G), non-Finnish Europeans (q78): genomes A/A 15,460, A/G 14,763, G/G 3,772; 33,995 people.
rs15285 (row 166, `genotypes-8-19967156-C-T.json`, alternate allele T), non-Finnish Europeans (q79 and q80): genomes C/C 17,029, C/T 14,048, T/T 2,896; exomes C/C 1, C/T 0, T/T 0; together C/C 17,030, C/T 14,048, T/T 2,896; 33,974 people.
rs4426183 (row 171, `genotypes-12-110935600-T-C.json`, alternate allele C), non-Finnish Europeans (q81): genomes C/T 16,553, C/C 10,987, T/T 6,422; 33,962 people.
rs10198124 (row 174, `genotypes-2-35216373-G-T.json`, alternate allele T), African and African American people (q82): genomes G/T 9,751, T/T 7,930, G/G 3,027; 20,708 people.
rs10198124 (row 174, `genotypes-2-35216373-G-T.json`, alternate allele T), non-Finnish Europeans (q83): genomes G/T 16,683, T/T 10,728, G/G 6,532; 33,943 people.

> [q84] data.variant.joint.filters[0] discrepant_frequencies

rs1049053 (row 103), gnomAD's own quality record of the site (`quality-6-32666628-C-T.json`): the joint record carries
the filter `discrepant_frequencies` (q84), gnomAD's mark that its genomes and exomes give different frequencies. The
call rate is low too: 56,840 non-Finnish European genome alleles called (q69) against 67,866 at row 159's site (q75),
and 394,998 exome alleles (q70) against 1,104,308 at row 8's (q32). So gnomAD's genotype order at this site (C/T
first) is not used for row 103's reference.
