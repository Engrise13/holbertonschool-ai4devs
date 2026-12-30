// add the integers from 1 through the limit
// for example, a limit of 3 should give 1 + 2 + 3

function sumUpTo(limit) {
    let total = 0;

    for (let number = 1; number <= limit; number++) {
        total += number;
    }

    return total;
}

function main() {
    const limit = 3;
    const total = sumUpTo(limit);
    console.log(total);

    const singleNumberTotal = sumUpTo(1);
    console.log(singleNumberTotal);
}

main();
