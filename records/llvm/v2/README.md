# LLVM baseline response storage

Submitted responses are stored as AES-256-GCM encrypted records. The key is kept separately by the learner. Do not commit the key or decrypted records to this public repository. No answer correctness is required to save a submission.

The Form A files are immutable snapshots. Add a new file for each submitted batch. Preserve skipped and IDK responses. Record grading separately after the learner finishes and requests review.

## Recover a record

Use Python 3 with the `cryptography` package and the learner's private key file.

```sh
python3 scripts/assessment_vault.py open \
  --key /path/to/private-key.json \
  --input records/llvm/v2/form-a/batch-01.enc.json \
  --output /path/to/private/batch-01.json
```

Keep decrypted output outside the repository. The authenticated context identifies the track, bank version, form and batch. A decryption failure indicates an incorrect key or damaged record.

## Save another submission

```sh
python3 scripts/assessment_vault.py seal \
  --key /path/to/private-key.json \
  --input /path/to/private/batch-03.json \
  --output records/llvm/v2/form-a/batch-03.enc.json \
  --context T72:llvm-screen-v2.0:A:batch3
```

Use a fresh random nonce for every encryption, as the script does. Verify a round trip before committing. Store the key and its backup privately.
