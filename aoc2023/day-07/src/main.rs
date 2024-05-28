mod part1;
mod part2;

use std::fs;

fn main() {
    // get file input
    let file_path = "./input.txt";
    let file_contents = fs.read_to_string(file_path).expect("Should be a valid file");
    println!("Hello, world!");
}
