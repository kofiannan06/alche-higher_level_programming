#!/usr/bin/node
const ParentSquare = require('./5-square');

module.exports = class Square extends ParentSquare {
  charPrint (c) {
    const character = c === undefined ? 'X' : String(c);
    for (let row = 0; row < this.height; row++) {
      console.log(character.repeat(this.width));
    }
  }
};
