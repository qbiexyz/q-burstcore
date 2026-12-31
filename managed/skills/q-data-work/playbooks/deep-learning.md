# Train, evaluate or debug a neural network

Identify the requested stage first. Scoring a frozen checkpoint needs no optimizer updates. A diagnosis can use existing logs. Confirm data eligibility, validation split, baseline and budget using [model evaluation](models.md) before training. Keep experiments separate from production.

## Choose a starting point

- For fixed features compare a multilayer perceptron (MLP) with a simple linear or tree baseline.
- For local spatial or temporal patterns consider a convolutional network (CNN). Verify channel order and the receptive field.
- For sequential updates consider an RNN or LSTM. Check sequence boundaries and reset hidden state between unrelated examples.
- For interactions across positions consider a Transformer. Verify padding, causal masks where needed, sequence length and memory cost.

Choose by input structure, data volume and deployment limits. Preserve existing architecture and weights when the scope excludes retraining.

## Fine-tune a vision model

Group crops, augmented variants, video frames and repeat observations by their source or subject before splitting. For example, moving one crop to validation while its original remains in training inflates apparent generalization. Check exact and near duplicates across groups. Fit preprocessing on training data only. Reopen sample images with labels after resizing, orientation correction and augmentation. Inspect bounding boxes or masks against the transformed pixels.

Keep validation transforms deterministic. Compare a frozen baseline and the candidate on the same held-out groups, including rare classes and missing labels. Track model and processor revisions, label map and split IDs with the [experiment](experiments.md). Recheck exported predictions in the target reader. Confirm data, weight and compute permissions before any remote work.

## Check a step before scaling up

Trace one representative batch through preprocessing, shape, dtype, device, target alignment, loss and parameter update. Check the loss contract. For example, multiclass cross-entropy commonly expects raw logits with integer class indices. Verify padding is excluded from both loss and metrics. For an authorized diagnostic, try fitting a tiny fixed subset without random augmentation. Success checks the training path only.

| Symptom | First discriminating check |
| --- | --- |
| Flat loss | Compare parameter values before and after one optimizer step. Inspect frozen parameters, missing gradients, learning rate and label alignment. |
| Vanishing or exploding gradients | Compare per-layer norms over steps. Locate the first nonfinite activation, loss or gradient. Test full precision on the same batch before changing clipping or learning rate. |
| Training improves, validation degrades | Check split and preprocessing consistency, then compare early stopping, regularization, dropout or augmentation on validation data. Preserve the best checkpoint separately from the latest. |
| GPU memory grows or runs out | Compare peak memory at fixed shapes. Check retained computation graphs and variable lengths. Reducing microbatch size changes effective batch size unless accumulation compensates. |
| Results change on repeated scoring | Check evaluation mode, stochastic transforms, batch normalization statistics, seeds and device kernels. |

With mixed precision and gradient scaling, accumulate scaled gradients first. Unscale once per optimizer before inspecting or clipping its gradients. Record skipped steps and align the learning rate schedule with actual updates. See [PyTorch AMP examples](https://docs.pytorch.org/docs/main/notes/amp_examples.html).

## Resume from a known boundary

Verify checkpoint provenance and compatibility with model, transforms, class map, data split and code. Use trusted artifacts only. For a training continuation, restore optimizer, scheduler, scaler, step, early stopping and sampler or random state as applicable. Prefer a completed update boundary. Partial accumulation or a mid-epoch restart can replay examples. If only weights survived, describe the result as a warm start.

Compare the first resumed batch ID, learning rate, loss and update with an uninterrupted reference where feasible. Document any lost state and limits on exact replay. Use [experiment tracking](experiments.md) for comparable runs.

## PyTorch examples

For a dedicated scoring instance, disable training behavior and gradient recording separately. This classification example assumes a prepared batch and class logits on the last axis.

```python
import torch

def predict_classes(model, batch):
    model.eval()
    with torch.inference_mode():
        return model(batch).argmax(dim=-1)
```

A minimal training restart at an epoch boundary can restore a model and optimizer from an already loaded, trusted state. This example assumes the same parameter groups, no scheduler or scaler, and a zero-based completed epoch.

```python
def restart_epoch(model, optimizer, state):
    model.load_state_dict(state["model"])
    optimizer.load_state_dict(state["optimizer"])
    model.train()
    return state["completed_epoch"] + 1
```

For serialization and restoration details, see [PyTorch saving and loading](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html).
