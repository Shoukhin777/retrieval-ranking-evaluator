# Retrieval Ranking Evaluator

Created and owned by Shoukhin.

Evaluate retrieval and RAG search rankings against explicit relevance judgments using precision, recall, MRR and graded nDCG at K.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "k": 3,
  "queries": [
    {
      "id": "query-a",
      "ranked": [
        "doc-a",
        "doc-b",
        "doc-c"
      ],
      "judgments": {
        "doc-a": 3,
        "doc-c": 1,
        "doc-d": 2
      }
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the calculation completed, not that real infrastructure is safe. Invalid input exits 2.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Queries with unique result IDs in ranked order, graded relevance judgments from zero to five, and a positive cutoff K. |
| Output | Per-query precision@K, recall@K, reciprocal rank@K, nDCG@K, unjudged counts and macro means over defined metrics. |
| Limitations | Offline labeled evaluation, not truthfulness, answer quality or search-engine certification. Unjudged documents are treated as nonrelevant but counted; recall and nDCG are undefined where no positive judgment exists. Precision divides by K, including missing result slots. |

Use synthetic or authorized inputs. Read the source and examples before integrating. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Rag #InformationRetrieval #AiEvaluation #Search #RankingMetrics #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
