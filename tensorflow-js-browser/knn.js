// KNN prediction with TensorFlow.js: scale the input, measure the distance to every training point,
// take the k nearest, and average their labels = the probability of buying.
function knnPredict(tf, model, age, salary) {
  return tf.tidy(() => {
    const x = tf.tensor1d([age, salary]).sub(tf.tensor1d(model.mean)).div(tf.tensor1d(model.scale));
    const dist = tf.tensor2d(model.points).sub(x).square().sum(1).sqrt();
    const { indices } = tf.topk(dist.neg(), model.k);          // k smallest distances
    const proba = tf.gather(tf.tensor1d(model.labels, 'float32'), indices).mean().dataSync()[0];
    return { proba, prediction: proba > 0.5 ? 1 : 0 };
  });
}
if (typeof module !== 'undefined') module.exports = { knnPredict };
