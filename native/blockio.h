/* Block reader of the on-disk report store. */
#ifndef REPORTS_BLOCKIO_H
#define REPORTS_BLOCKIO_H

#include <stdint.h>

#define BLOCK_SIZE 4096

#define BLOCKIO_OK 0
#define BLOCKIO_EIO -1
#define BLOCKIO_ESHORT -2
#define BLOCKIO_ECORRUPT -3

struct block {
    uint32_t checksum;
    uint8_t data[BLOCK_SIZE];
};

int read_block(int fd, uint64_t index, struct block *out);
uint32_t block_crc32(const uint8_t *data, uint32_t len);

#endif
