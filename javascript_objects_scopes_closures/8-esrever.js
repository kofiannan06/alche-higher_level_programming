#!/usr/bin/node
exports.esrever = function (list) {
  const result = [];
  for (let index = list.length - 1; index >= 0; index--) {
    result.push(list[index]);
  }
  return result;
};
